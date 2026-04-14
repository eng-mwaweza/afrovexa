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
    
    class Meta:
        model = Post
        fields = ['id', 'title', 'slug', 'content', 'excerpt', 'image_url', 
                  'post_type', 'category', 'category_name', 'author', 'author_name', 
                  'tags', 'views_count', 'is_published', 'is_featured', 
                  'comment_count', 'created_at', 'updated_at']
    
    def get_comment_count(self, obj):
        return obj.comments.count()

class PostDetailSerializer(PostSerializer):
    comments = serializers.SerializerMethodField()
    
    class Meta:
        model = Post
        fields = ['id', 'title', 'slug', 'content', 'excerpt', 'image_url', 
                  'post_type', 'category', 'category_name', 'author', 'author_name', 
                  'tags', 'views_count', 'is_published', 'is_featured', 
                  'comment_count', 'comments', 'created_at', 'updated_at']
    
    def get_comments(self, obj):
        comments = obj.comments.filter(is_approved=True)[:20]
        return CommentSerializer(comments, many=True).data