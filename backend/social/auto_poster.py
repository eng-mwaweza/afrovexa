import requests
import logging
from datetime import datetime
from django.conf import settings
from .models import SocialPost, SocialSettings

logger = logging.getLogger(__name__)

class SocialMediaAutoPoster:
    """Automatically post new articles to social media platforms"""
    
    def __init__(self):
        self.facebook_token = None
        self.facebook_page_id = None
        self.instagram_token = None
        self.instagram_page_id = None
        self._load_settings()
    
    def _load_settings(self):
        """Load social media settings from database"""
        try:
            # Load Facebook settings
            fb_settings = SocialSettings.objects.filter(platform='facebook', is_active=True).first()
            if fb_settings:
                self.facebook_token = fb_settings.access_token
                self.facebook_page_id = fb_settings.page_id
                print(f"✅ Loaded Facebook settings")
            else:
                print("⚠️ No active Facebook settings found")
            
            # Load Instagram settings
            ig_settings = SocialSettings.objects.filter(platform='instagram', is_active=True).first()
            if ig_settings:
                self.instagram_token = ig_settings.access_token
                self.instagram_page_id = ig_settings.page_id
                print(f"✅ Loaded Instagram settings")
            
        except Exception as e:
            print(f"Error loading social settings: {e}")
    
    def auto_post_article(self, post, platform='facebook'):
        """Auto-post an article when published - with duplicate prevention"""
        
        # Check if already posted to this platform
        existing = SocialPost.objects.filter(post=post, platform=platform, status='published').exists()
        if existing:
            print(f"⚠️ Already posted to {platform}, skipping...")
            return False
        
        # Check for pending posts to avoid duplicates
        pending = SocialPost.objects.filter(post=post, platform=platform, status='pending').exists()
        if pending:
            print(f"⚠️ Already have a pending post to {platform}, skipping...")
            return False
        
        # Create social post record
        social_post = SocialPost.objects.create(
            post=post,
            platform=platform,
            message=post.excerpt or (post.content[:200] if post.content else post.title),
            status='pending'
        )
        print(f"✅ Created social post record (ID: {social_post.id}) for {platform}")
        
        # Post to selected platform
        if platform == 'facebook':
            return self.post_to_facebook(social_post)
        elif platform == 'instagram':
            return self.post_to_instagram(social_post)
        elif platform == 'twitter':
            return self.post_to_twitter(social_post)
        elif platform == 'linkedin':
            return self.post_to_linkedin(social_post)
        
        return False
    
    def post_to_facebook(self, social_post):
        """Post article to Facebook Page"""
        print(f"📘 Posting to Facebook: {social_post.post.title}")
        
        if not self.facebook_token or not self.facebook_page_id:
            error_msg = "Facebook credentials not configured. Please add them in Django admin."
            print(f"❌ {error_msg}")
            social_post.status = 'failed'
            social_post.error_message = error_msg
            social_post.save()
            return False
        
        try:
            # Create post URL
            post_url = f"https://afrovexa.com/post/{social_post.post.slug}/"
            
            # Prepare message
            message = f"{social_post.post.title}\n\n{social_post.message}\n\nRead more: {post_url}"
            
            # Post to Facebook
            response = requests.post(
                f"https://graph.facebook.com/{self.facebook_page_id}/feed",
                params={
                    'access_token': self.facebook_token,
                    'message': message,
                    'link': post_url
                }
            )
            
            if response.status_code == 200:
                data = response.json()
                social_post.status = 'published'
                social_post.post_url = f"https://facebook.com/{data.get('id', '')}"
                social_post.published_at = datetime.now()
                social_post.save()
                print(f"✅ Successfully posted to Facebook!")
                return True
            else:
                error = response.json().get('error', {}).get('message', 'Unknown error')
                print(f"❌ Facebook API error: {error}")
                social_post.status = 'failed'
                social_post.error_message = error
                social_post.save()
                return False
                
        except Exception as e:
            print(f"❌ Exception: {e}")
            social_post.status = 'failed'
            social_post.error_message = str(e)
            social_post.save()
            return False
    
    def post_to_instagram(self, social_post):
        """Post article to Instagram (via Facebook Graph API)"""
        print(f"📸 Posting to Instagram: {social_post.post.title}")
        
        if not self.instagram_token or not self.instagram_page_id:
            error_msg = "Instagram credentials not configured. Please add them in Django admin."
            print(f"❌ {error_msg}")
            social_post.status = 'failed'
            social_post.error_message = error_msg
            social_post.save()
            return False
        
        try:
            # Instagram requires an image. For now, we'll use a placeholder approach
            # You'll need to upload an image first, then create the post
            
            # This is a simplified version - full Instagram API requires image upload
            post_url = f"https://afrovexa.com/post/{social_post.post.slug}/"
            caption = f"{social_post.post.title}\n\n{social_post.message[:200]}\n\nRead more: {post_url}"
            
            # Get Instagram Business Account ID
            accounts_response = requests.get(
                f"https://graph.facebook.com/v18.0/{self.instagram_page_id}/accounts",
                params={'access_token': self.instagram_token}
            )
            
            if accounts_response.status_code == 200:
                accounts = accounts_response.json()
                # For now, just mark as pending (requires image upload)
                social_post.status = 'pending'
                social_post.error_message = "Instagram posting requires image upload. Feature coming soon."
                social_post.save()
                print(f"⚠️ Instagram posting requires image upload")
                return False
            else:
                social_post.status = 'failed'
                social_post.error_message = "Could not get Instagram business account"
                social_post.save()
                return False
                
        except Exception as e:
            print(f"❌ Instagram error: {e}")
            social_post.status = 'failed'
            social_post.error_message = str(e)
            social_post.save()
            return False
    
    def post_to_twitter(self, social_post):
        """Post article to Twitter/X"""
        print(f"🐦 Posting to Twitter: {social_post.post.title}")
        
        # Check if tweepy is installed
        try:
            import tweepy
        except ImportError:
            error_msg = "Tweepy not installed. Install with: pip install tweepy"
            print(f"❌ {error_msg}")
            social_post.status = 'failed'
            social_post.error_message = error_msg
            social_post.save()
            return False
        
        # Get Twitter credentials from settings
        twitter_api_key = getattr(settings, 'TWITTER_API_KEY', None)
        twitter_api_secret = getattr(settings, 'TWITTER_API_SECRET', None)
        twitter_access_token = getattr(settings, 'TWITTER_ACCESS_TOKEN', None)
        twitter_access_secret = getattr(settings, 'TWITTER_ACCESS_SECRET', None)
        
        if not all([twitter_api_key, twitter_api_secret, twitter_access_token, twitter_access_secret]):
            error_msg = "Twitter credentials not configured in settings.py"
            print(f"❌ {error_msg}")
            social_post.status = 'failed'
            social_post.error_message = error_msg
            social_post.save()
            return False
        
        try:
            auth = tweepy.OAuthHandler(twitter_api_key, twitter_api_secret)
            auth.set_access_token(twitter_access_token, twitter_access_secret)
            api = tweepy.API(auth)
            
            post_url = f"https://afrovexa.com/post/{social_post.post.slug}/"
            tweet = f"{social_post.post.title}\n\n{post_url}"
            
            if len(tweet) > 280:
                tweet = f"{social_post.post.title[:200]}...\n\n{post_url}"
            
            result = api.update_status(tweet)
            social_post.status = 'published'
            social_post.post_url = f"https://twitter.com/{result.user.screen_name}/status/{result.id}"
            social_post.published_at = datetime.now()
            social_post.save()
            print(f"✅ Successfully posted to Twitter!")
            return True
            
        except Exception as e:
            print(f"❌ Twitter error: {e}")
            social_post.status = 'failed'
            social_post.error_message = str(e)
            social_post.save()
            return False
    
    def post_to_linkedin(self, social_post):
        """Post article to LinkedIn"""
        print(f"🔗 Posting to LinkedIn: {social_post.post.title}")
        
        linkedin_token = getattr(settings, 'LINKEDIN_ACCESS_TOKEN', None)
        linkedin_person_id = getattr(settings, 'LINKEDIN_PERSON_ID', None)
        
        if not linkedin_token or not linkedin_person_id:
            error_msg = "LinkedIn credentials not configured in settings.py"
            print(f"❌ {error_msg}")
            social_post.status = 'failed'
            social_post.error_message = error_msg
            social_post.save()
            return False
        
        try:
            headers = {
                'Authorization': f'Bearer {linkedin_token}',
                'Content-Type': 'application/json',
                'X-Restli-Protocol-Version': '2.0.0'
            }
            
            post_url = f"https://afrovexa.com/post/{social_post.post.slug}/"
            
            data = {
                "author": f"urn:li:person:{linkedin_person_id}",
                "lifecycleState": "PUBLISHED",
                "specificContent": {
                    "com.linkedin.ugc.ShareContent": {
                        "shareCommentary": {
                            "text": f"{social_post.post.title}\n\n{social_post.message[:200]}"
                        },
                        "shareMediaCategory": "ARTICLE",
                        "media": [{
                            "status": "READY",
                            "originalUrl": post_url,
                            "title": {"text": social_post.post.title}
                        }]
                    }
                },
                "visibility": {
                    "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
                }
            }
            
            response = requests.post(
                "https://api.linkedin.com/v2/ugcPosts",
                headers=headers,
                json=data
            )
            
            if response.status_code == 201:
                social_post.status = 'published'
                social_post.published_at = datetime.now()
                social_post.save()
                print(f"✅ Successfully posted to LinkedIn!")
                return True
            else:
                error = response.json().get('message', 'Unknown error')
                print(f"❌ LinkedIn error: {error}")
                social_post.status = 'failed'
                social_post.error_message = error
                social_post.save()
                return False
                
        except Exception as e:
            print(f"❌ LinkedIn error: {e}")
            social_post.status = 'failed'
            social_post.error_message = str(e)
            social_post.save()
            return False