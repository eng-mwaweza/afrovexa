import requests
from bs4 import BeautifulSoup
from django.utils.text import slugify
from posts.models import Post
from categories.models import Category
from django.contrib.auth import get_user_model
from datetime import datetime

User = get_user_model()

def scrape_without_ai():
    """Scrape news without AI processing - uses original headlines"""
    
    # Define news sources
    sources = {
        'techcrunch': {
            'url': 'https://techcrunch.com/',
            'selector': 'a.post-block__title__link',
            'category': 'tech',
            'name': 'TechCrunch'
        },
        'bbc_tech': {
            'url': 'https://www.bbc.com/news/technology',
            'selector': 'a[data-testid="internal-link"]',
            'category': 'tech',
            'name': 'BBC Technology'
        },
        'cnn_africa': {
            'url': 'https://edition.cnn.com/africa',
            'selector': 'span.container__headline-text',
            'category': 'news',
            'name': 'CNN Africa'
        },
        'espn': {
            'url': 'https://www.espn.com/soccer/',
            'selector': 'h1.headline__title',
            'category': 'sports',
            'name': 'ESPN'
        }
    }
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    # Get or create admin user
    admin_user = User.objects.filter(username='admin').first()
    if not admin_user:
        admin_user = User.objects.create_superuser(
            username='admin',
            email='admin@afrovexa.com',
            password='admin123'
        )
        print("✅ Created admin user (password: admin123)")
    
    created_count = 0
    skipped_count = 0
    
    print("\n🚀 Starting news scraping...\n")
    
    for source_name, source in sources.items():
        print(f"📡 Fetching from {source['name']}...")
        
        try:
            response = requests.get(source['url'], headers=headers, timeout=15)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            articles = soup.select(source['selector'])
            
            print(f"   Found {len(articles)} potential articles")
            
            for article in articles[:10]:  # Get top 10 from each source
                title = article.get_text(strip=True)
                
                # Get link if available
                link = article.get('href', '')
                if link and not link.startswith('http'):
                    link = requests.compat.urljoin(source['url'], link)
                
                # Filter valid titles
                if title and len(title) > 15 and len(title) < 200:
                    slug = slugify(title[:50])
                    
                    # Check if post already exists
                    if Post.objects.filter(slug=slug).exists():
                        skipped_count += 1
                        continue
                    
                    # Get category
                    category = Category.objects.filter(slug=source['category']).first()
                    if not category:
                        category = Category.objects.first()
                    
                    # Create post as draft
                    post = Post.objects.create(
                        title=title,
                        slug=slug,
                        content=f"""
<h2>{title}</h2>

<p><strong>Source:</strong> <a href="{link}">{source['name']}</a></p>

<p>This article was automatically fetched from {source['name']}. 
Content will be enhanced and localized for African readers soon.</p>

<p>Original source: <a href="{link}">Read original article</a></p>

<hr>
<p><em>Afrovexa - Bridging entertainment with technical and business opportunities in Africa</em></p>
                        """,
                        excerpt=title[:200] + "...",
                        image_url="",
                        post_type='news',
                        category=category,
                        author=admin_user,
                        tags=source['category'],
                        is_published=False,  # Save as draft for review
                        created_at=datetime.now()
                    )
                    
                    created_count += 1
                    print(f"   ✅ Created: {title[:60]}...")
                    
        except Exception as e:
            print(f"   ❌ Error fetching {source['name']}: {str(e)[:100]}")
    
    print(f"\n" + "="*50)
    print(f"📊 SUMMARY:")
    print(f"   ✅ Created: {created_count} new draft posts")
    print(f"   ⏭️  Skipped: {skipped_count} existing posts")
    print(f"\n📝 Next steps:")
    print(f"   1. Go to http://localhost:8000/admin to review drafts")
    print(f"   2. Edit and publish your favorite articles")
    print(f"   3. Add images to make posts more engaging")
    print("="*50)

def scrape_tanzania_news():
    """Fetch Tanzania-specific news sources"""
    
    tz_sources = [
        {
            'url': 'https://www.thecitizen.co.tz/',
            'selector': 'h2 a',
            'category': 'news',
            'name': 'The Citizen Tanzania'
        },
        {
            'url': 'https://www.ippmedia.com/',
            'selector': 'h3 a',
            'category': 'news',
            'name': 'IPP Media'
        }
    ]
    
    headers = {'User-Agent': 'Mozilla/5.0'}
    admin_user = User.objects.filter(username='admin').first()
    created_count = 0
    
    print("\n🇹🇿 Fetching Tanzania news...\n")
    
    for source in tz_sources:
        try:
            response = requests.get(source['url'], headers=headers, timeout=15)
            soup = BeautifulSoup(response.text, 'html.parser')
            articles = soup.select(source['selector'])
            
            for article in articles[:5]:
                title = article.get_text(strip=True)
                if title and len(title) > 15:
                    slug = slugify(title[:50])
                    
                    if not Post.objects.filter(slug=slug).exists():
                        category = Category.objects.filter(slug=source['category']).first()
                        
                        Post.objects.create(
                            title=f"🇹🇿 {title}",
                            slug=slug,
                            content=f"Source: {source['url']}\n\n{title}",
                            excerpt=title[:150],
                            post_type='news',
                            category=category,
                            author=admin_user,
                            is_published=False
                        )
                        created_count += 1
                        print(f"   ✅ Created: {title[:50]}...")
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    print(f"\n✅ Created {created_count} Tanzania news drafts")

if __name__ == "__main__":
    scrape_without_ai()