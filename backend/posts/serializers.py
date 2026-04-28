from rest_framework import serializers
from .models import Post, Comment
from categories.models import Category
from django.contrib.auth import get_user_model

User = get_user_model()

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role']

class CommentSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = Comment
        fields = ['id', 'post', 'user', 'user_name', 'comment_text', 'is_approved', 'created_at']
        read_only_fields = ['user', 'is_approved', 'created_at']

class PostSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.username', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    comment_count = serializers.SerializerMethodField()
    # Add this field to get the full image URL from Cloudinary
    display_image = serializers.SerializerMethodField()
    
    class Meta:
        model = Post
        fields = ['id', 'title', 'slug', 'content', 'excerpt', 'image_url', 'image',
                  'post_type', 'category', 'category_name', 'author', 'author_name', 
                  'tags', 'views_count', 'is_published', 'is_featured', 
                  'comment_count', 'display_image', 'created_at', 'updated_at']
    
    def get_comment_count(self, obj):
        return obj.comments.count()
    
    def get_display_image(self, obj):
        """Return the full image URL for frontend display"""
        # Priority: uploaded image (Cloudinary) -> image_url -> None
        if obj.image:
            return obj.image.url
        if obj.image_url:
            return obj.image_url
        return None

class PostDetailSerializer(PostSerializer):
    comments = serializers.SerializerMethodField()
    
    class Meta(PostSerializer.Meta):
        fields = PostSerializer.Meta.fields + ['comments']
    
    def get_comments(self, obj):
        comments = obj.comments.filter(is_approved=True)[:20]
        return CommentSerializer(comments, many=True).data