from django.contrib import admin
from .models import SocialPost, SocialSettings

@admin.register(SocialPost)
class SocialPostAdmin(admin.ModelAdmin):
    list_display = ['post', 'platform', 'status', 'published_at', 'created_at']
    list_filter = ['platform', 'status']
    search_fields = ['post__title', 'message']
    readonly_fields = ['post_url', 'error_message']

@admin.register(SocialSettings)
class SocialSettingsAdmin(admin.ModelAdmin):
    list_display = ['platform', 'is_active', 'created_at']
    list_filter = ['is_active', 'platform']
    
    fieldsets = (
        ('Platform Settings', {
            'fields': ('platform', 'is_active')
        }),
        ('Facebook Settings', {
            'fields': ('access_token', 'page_id'),
            'classes': ('wide',),
            'description': 'Get your Facebook access token from developers.facebook.com'
        }),
    )