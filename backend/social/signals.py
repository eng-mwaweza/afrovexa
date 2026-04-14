from django.db.models.signals import post_save
from django.dispatch import receiver
from posts.models import Post
from .auto_poster import SocialMediaAutoPoster
import logging

logger = logging.getLogger(__name__)

@receiver(post_save, sender=Post)
def auto_post_on_publish(sender, instance, created, **kwargs):
    """Automatically post to social media when article is published"""
    # Only post if the post is published
    if instance.is_published:
        # For new posts created as published
        if created:
            print(f"🔔 New published post detected: {instance.title}")
            _post_to_social_media(instance)
        else:
            # For existing posts that were updated from draft to published
            # Check if this is the first time being published
            try:
                old_instance = Post.objects.get(pk=instance.pk)
                if not old_instance.is_published and instance.is_published:
                    print(f"🔔 Draft published detected: {instance.title}")
                    _post_to_social_media(instance)
            except Post.DoesNotExist:
                pass

def _post_to_social_media(post):
    """Helper function to post to social media with duplicate prevention"""
    # Define which platforms to post to (you can make this configurable)
    platforms = ['facebook', 'twitter', 'linkedin']  # Add 'instagram' when ready
    
    poster = SocialMediaAutoPoster()
    
    for platform in platforms:
        print(f"📤 Attempting to post to {platform}...")
        result = poster.auto_post_article(post, platform)
        print(f"   Result: {result}")