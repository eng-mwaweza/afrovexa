from rest_framework import generics, permissions, filters
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from django.db.models import Q
from .models import BlogPost, BlogCategory, BlogComment
from .serializers import (
    BlogPostSerializer, BlogPostDetailSerializer, 
    BlogCategorySerializer, BlogCommentSerializer
)

class BlogPostListAPIView(generics.ListCreateAPIView):
    serializer_class = BlogPostSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'content', 'tags', 'excerpt']
    ordering_fields = ['published_at', 'views_count', 'likes_count']
    
    def get_queryset(self):
        queryset = BlogPost.objects.filter(status='published')
        
        # Filter by category
        category = self.request.query_params.get('category')
        if category:
            queryset = queryset.filter(category__slug=category)
        
        # Search by tag
        tag = self.request.query_params.get('tag')
        if tag:
            queryset = queryset.filter(tags__icontains=tag)
        
        # Featured posts
        featured = self.request.query_params.get('featured')
        if featured == 'true':
            queryset = queryset.filter(is_featured=True)
        
        return queryset
    
    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.IsAdminUser()]
        return [permissions.AllowAny()]

class BlogPostDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostDetailSerializer
    lookup_field = 'slug'
    
    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        # Increment view count
        instance.views_count += 1
        instance.save(update_fields=['views_count'])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

class BlogCategoryListAPIView(generics.ListAPIView):
    queryset = BlogCategory.objects.all()
    serializer_class = BlogCategorySerializer
    permission_classes = [permissions.AllowAny]  # Add this

class BlogCommentCreateAPIView(generics.CreateAPIView):
    serializer_class = BlogCommentSerializer
    permission_classes = [permissions.IsAuthenticated]  # Keep this for comments
    
    def perform_create(self, serializer):
        post_id = self.kwargs.get('post_id')
        post = BlogPost.objects.get(id=post_id)
        serializer.save(user=self.request.user, post=post)

@api_view(['POST'])
@permission_classes([permissions.AllowAny])  # THIS IS THE FIX!
def like_blog_post(request, slug):
    """Like/unlike a blog post"""
    try:
        post = BlogPost.objects.get(slug=slug)
        post.likes_count += 1
        post.save()
        return Response({'likes': post.likes_count})
    except BlogPost.DoesNotExist:
        return Response({'error': 'Post not found'}, status=404)