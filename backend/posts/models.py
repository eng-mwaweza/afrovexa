from django.db import models
from django.utils.text import slugify
from django.contrib.auth import get_user_model
from django_ckeditor_5.fields import CKEditor5Field

User = get_user_model()

class Post(models.Model):
    POST_TYPES = (
        ('news', 'News'),
        ('blog', 'Blog'),
    )
    
    title = models.CharField(max_length=500)
    slug = models.SlugField(unique=True, blank=True)
    # Changed from TextField to CKEditor5Field for rich text editing
    content = CKEditor5Field(
        config_name='default',
        help_text="Main content of the post with rich text formatting (bold, lists, images, etc.)"
    )
    excerpt = models.TextField(blank=True, help_text="Short description for preview")
    image_url = models.URLField(blank=True, null=True)
    image = models.ImageField(upload_to='posts/', blank=True, null=True)
    post_type = models.CharField(max_length=10, choices=POST_TYPES, default='news')
    category = models.ForeignKey('categories.Category', on_delete=models.CASCADE, related_name='posts')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    tags = models.CharField(max_length=500, blank=True)
    views_count = models.IntegerField(default=0)
    is_published = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        if not self.excerpt and self.content:
            # Strip HTML tags for excerpt
            import re
            plain_text = re.sub(r'<[^>]+>', '', self.content)
            self.excerpt = plain_text[:200] + "..."
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-created_at']

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    comment_text = models.TextField()
    is_approved = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Comment by {self.user.username} on {self.post.title}"
    
    class Meta:
        ordering = ['-created_at']