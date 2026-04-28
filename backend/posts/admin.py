from django.contrib import admin
from .models import Post, Comment
from django_ckeditor_5.widgets import CKEditor5Widget
from django.db import models

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'post_type', 'is_published', 'views_count', 'created_at']
    list_filter = ['is_published', 'post_type', 'category', 'created_at']
    search_fields = ['title', 'content', 'tags']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['views_count']
    date_hierarchy = 'created_at'
    
    # Add this to use CKEditor 5 widget for the content field
    formfield_overrides = {
        models.TextField: {'widget': CKEditor5Widget(config_name='default')},
    }

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['post', 'user', 'comment_text', 'is_approved', 'created_at']
    list_filter = ['is_approved', 'created_at']
    search_fields = ['comment_text', 'user__username']