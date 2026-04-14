from django.core.management.base import BaseCommand
from django.utils.text import slugify
from scraper.scraper_service import NewsScraper, AIRewriter
from posts.models import Post
from categories.models import Category
from django.contrib.auth import get_user_model
from datetime import datetime
import logging

User = get_user_model()
logger = logging.getLogger(__name__)

class Command(BaseCommand):
    help = 'Scrape news from external sources and save as drafts'
    
    def handle(self, *args, **kwargs):
        self.stdout.write("Starting news scraping...")
        
        # Get or create default admin user for author
        admin_user, _ = User.objects.get_or_create(
            username='scraper_bot',
            defaults={
                'email': 'scraper@afrovexa.com',
                'is_staff': True,
                'role': 'editor'
            }
        )
        
        # Initialize scraper
        scraper = NewsScraper()
        ai_rewriter = AIRewriter()
        
        # Fetch news from all sources
        all_news = scraper.fetch_all_sources()
        self.stdout.write(f"Fetched {len(all_news)} articles total")
        
        created_count = 0
        for news_item in all_news:
            try:
                # Check if post already exists
                slug = slugify(news_item['title'][:50])
                if Post.objects.filter(slug=slug).exists():
                    continue
                
                # Get category
                category_name = news_item['category']
                category = Category.objects.filter(name=category_name).first()
                if not category:
                    category = Category.objects.first()
                
                # Rewrite title with AI
                rewritten_title = ai_rewriter.rewrite_content(news_item['title'])
                
                # Create post as draft
                post = Post.objects.create(
                    title=rewritten_title,
                    slug=slugify(rewritten_title[:50]),
                    content=f"Source: {news_item['source_url']}\n\nOriginal: {news_item['title']}\n\nThis is an auto-fetched article pending review.",
                    excerpt=f"Fetched from {news_item['source_name']} on {datetime.now().strftime('%Y-%m-%d')}",
                    image_url="",
                    post_type='news',
                    category=category,
                    author=admin_user,
                    tags=news_item['source_name'],
                    is_published=False,  # Save as draft for review
                )
                
                created_count += 1
                self.stdout.write(f"Created draft: {rewritten_title[:50]}...")
                
            except Exception as e:
                logger.error(f"Error saving article: {str(e)}")
                self.stdout.write(self.style.ERROR(f"Error: {str(e)}"))
        
        self.stdout.write(self.style.SUCCESS(f"Successfully created {created_count} draft posts!"))