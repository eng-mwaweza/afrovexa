from rest_framework import serializers
from .models import BlogPost, BlogCategory, BlogComment
from django.contrib.auth import get_user_model

User = get_user_model()

class BlogCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogCategory
        fields = ['id', 'name', 'slug', 'description', 'icon', 'order']

class BlogCommentSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = BlogComment
        fields = ['id', 'post', 'user', 'user_name', 'comment', 'is_approved', 'created_at']
        read_only_fields = ['user', 'is_approved']

class BlogPostSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    author_name = serializers.CharField(source='author.username', read_only=True)
    comment_count = serializers.SerializerMethodField()
    
    class Meta:
        model = BlogPost
        fields = [
            'id', 'title', 'slug', 'content', 'excerpt', 'featured_image',
            'category', 'category_name', 'author', 'author_name', 'tags',
            'seo_title', 'seo_description', 'seo_keywords',
            'read_time', 'views_count', 'likes_count',
            'status', 'is_featured', 'published_at', 'comment_count'
        ]
    
    def get_comment_count(self, obj):
        return obj.comments.filter(is_approved=True).count()

class BlogPostDetailSerializer(BlogPostSerializer):
    comments = serializers.SerializerMethodField()
    
    class Meta(BlogPostSerializer.Meta):
        fields = BlogPostSerializer.Meta.fields + ['comments']
    
    def get_comments(self, obj):
        comments = obj.comments.filter(is_approved=True)[:20]
        return BlogCommentSerializer(comments, many=True).data