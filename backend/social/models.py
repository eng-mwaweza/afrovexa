from django.db import models
from posts.models import Post

class SocialPost(models.Model):
    PLATFORM_CHOICES = [
        ('facebook', 'Facebook'),
        ('instagram', 'Instagram'),
        ('twitter', 'Twitter'),
        ('linkedin', 'LinkedIn'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('published', 'Published'),
        ('failed', 'Failed'),
    ]
    
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='social_posts')
    platform = models.CharField(max_length=20, choices=PLATFORM_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    message = models.TextField()
    image_url = models.URLField(blank=True, null=True)
    post_url = models.URLField(blank=True, null=True)
    error_message = models.TextField(blank=True)
    scheduled_time = models.DateTimeField(null=True, blank=True)
    published_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.platform} - {self.post.title[:50]}"

class SocialSettings(models.Model):
    platform = models.CharField(max_length=20, choices=SocialPost.PLATFORM_CHOICES, unique=True)
    access_token = models.TextField(blank=True, help_text="API access token")
    page_id = models.CharField(max_length=100, blank=True, help_text="Facebook page ID")
    is_active = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.platform} Settings"