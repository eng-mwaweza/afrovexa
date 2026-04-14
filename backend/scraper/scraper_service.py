import requests
from bs4 import BeautifulSoup
from django.conf import settings
from datetime import datetime
import logging
from .ai_service import rewrite_for_afrovexa, generate_seo_tags, summarize_for_africa

logger = logging.getLogger(__name__)

class NewsScraper:
    """Main scraper engine for fetching news from various sources"""
    
    SOURCES = {
        'techcrunch': {
            'url': 'https://techcrunch.com/',
            'headline_selector': 'a.post-block__title__link',
            'category': 'tech'
        },
        'bbc_tech': {
            'url': 'https://www.bbc.com/news/technology',
            'headline_selector': 'a[data-testid="internal-link"]',
            'category': 'tech'
        },
        'cnn_africa': {
            'url': 'https://edition.cnn.com/africa',
            'headline_selector': 'span.container__headline-text',
            'category': 'news'
        },
        'espn': {
            'url': 'https://www.espn.com/soccer/',
            'headline_selector': 'h1.headline__title',
            'category': 'sports'
        }
    }
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def fetch_news(self, source_name):
        """Fetch news from a specific source"""
        source = self.SOURCES.get(source_name)
        if not source:
            return []
        
        try:
            response = requests.get(source['url'], headers=self.headers, timeout=15)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            
            articles = soup.select(source['headline_selector'])
            news_items = []
            
            for article in articles[:10]:
                title = article.get_text(strip=True)
                link = article.get('href', '')
                
                if link and not link.startswith('http'):
                    link = requests.compat.urljoin(source['url'], link)
                
                if title and len(title) > 10:
                    # Rewrite title using AI
                    rewritten_title = rewrite_for_afrovexa(title, source['category'])
                    
                    news_items.append({
                        'title': rewritten_title,
                        'original_title': title,
                        'source_url': link,
                        'source_name': source_name,
                        'category': source['category'],
                        'fetched_at': datetime.now().isoformat()
                    })
            
            logger.info(f"Fetched {len(news_items)} articles from {source_name}")
            return news_items
            
        except Exception as e:
            logger.error(f"Error fetching from {source_name}: {str(e)}")
            return []
    
    def fetch_all_sources(self):
        """Fetch news from all configured sources"""
        all_news = []
        for source_name in self.SOURCES.keys():
            news = self.fetch_news(source_name)
            all_news.extend(news)
        return all_news


class AIRewriter:
    """Handles AI-powered content rewriting using templates (no API key needed)"""
    
    @staticmethod
    def rewrite_content(original_title, original_content=""):
        """Rewrite content to be unique and engaging for African audience"""
        # Template-based rewriting that always works
        templates = [
            f"🔥 {original_title} - This is making waves across East Africa!",
            f"📢 Breaking: {original_title} - Here's what you need to know.",
            f"✨ {original_title} - Stay informed with Afrovexa.",
            f"🚀 {original_title} - This matters for African tech and innovation.",
            f"📰 {original_title} - Read the full story on Afrovexa.",
            f"💡 {original_title} - Here's why this matters for you.",
            f"📌 {original_title} - Don't miss this update from Afrovexa."
        ]
        
        # Simple rotation based on title length
        import random
        return random.choice(templates)
    
    @staticmethod
    def generate_summary(content):
        """Generate a short summary without AI"""
        if not content or len(content) < 100:
            return content
        
        # Take first 3 sentences or first 250 characters
        sentences = content.split('.')[:3]
        summary = '. '.join(sentences)
        
        if len(summary) > 250:
            summary = summary[:250] + "..."
        
        return summary