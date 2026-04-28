from django.contrib import admin
from django import forms
from .models import BlogPost, BlogCategory, BlogComment
from django_ckeditor_5.widgets import CKEditor5Widget

# Use CKEditor 5 widget for the content field
class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = '__all__'
        widgets = {
            'content': CKEditor5Widget(config_name='default', attrs={'class': 'ckeditor5-widget'}),
        }

@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'order', 'icon']
    list_editable = ['order']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']

@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    form = BlogPostForm
    list_display = ['title', 'category', 'author', 'status', 'views_count', 'likes_count', 'published_at']
    list_filter = ['status', 'category', 'is_featured', 'created_at']
    search_fields = ['title', 'content', 'tags']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['views_count', 'likes_count', 'read_time']
    
    fieldsets = (
        ('Content', {
            'fields': ('title', 'slug', 'category', 'content', 'excerpt', 'featured_image', 'image_alt_text')
        }),
        ('SEO', {
            'fields': ('seo_title', 'seo_description', 'seo_keywords', 'tags'),
            'classes': ('collapse',)
        }),
        ('Publication', {
            'fields': ('status', 'is_featured', 'scheduled_for', 'author'),
            'classes': ('collapse',)
        }),
        ('Metrics', {
            'fields': ('views_count', 'likes_count', 'read_time'),
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        if not obj.author_id:
            obj.author = request.user
        super().save_model(request, obj, form, change)

@admin.register(BlogComment)
class BlogCommentAdmin(admin.ModelAdmin):
    list_display = ['post', 'user', 'comment', 'is_approved', 'created_at']
    list_filter = ['is_approved', 'created_at']
    search_fields = ['comment', 'user__username', 'post__title']
    actions = ['approve_comments']
    
    def approve_comments(self, request, queryset):
        queryset.update(is_approved=True)
    approve_comments.short_description = "Approve selected comments"