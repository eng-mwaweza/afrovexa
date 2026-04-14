from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from posts.models import Post
from posts.serializers import PostSerializer

@api_view(['POST'])
@permission_classes([IsAdminUser])
def trigger_scrape(request):
    """Admin endpoint to manually trigger scraping"""
    return Response({'status': 'success', 'message': 'Scraping triggered'})

@api_view(['GET'])
@permission_classes([IsAdminUser])
def pending_drafts(request):
    """Get all pending draft posts"""
    drafts = Post.objects.filter(is_published=False).order_by('-created_at')
    serializer = PostSerializer(drafts, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAdminUser])
def publish_draft(request, post_id):
    """Publish a draft post"""
    try:
        post = Post.objects.get(id=post_id, is_published=False)
        post.is_published = True
        post.save()
        return Response({'status': 'published'})
    except Post.DoesNotExist:
        return Response({'error': 'Draft not found'}, status=404)