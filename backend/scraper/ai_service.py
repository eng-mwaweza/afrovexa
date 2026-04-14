import google.generativeai as genai
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

# Configure Gemini
if settings.GEMINI_API_KEY:
    genai.configure(api_key=settings.GEMINI_API_KEY)
    # Use gemini-2.0-flash (available and fast)
    model = genai.GenerativeModel('models/gemini-2.0-flash')
else:
    model = None
    logger.warning("Gemini API key not configured")

def rewrite_for_afrovexa(raw_content, category):
    """Rewrite scraped content uniquely for Afrovexa audience"""
    if not model:
        return raw_content
    
    prompts = {
        'tech': f"""Rewrite this tech news for an East African audience (Tanzania/Kenya/Uganda).
        Make it engaging and add local context. Keep it under 300 words.
        
        Original: {raw_content[:1500]}
        
        Rewritten version:""",
        
        'entertainment': f"""Rewrite this entertainment news for East African youth.
        Make it fun, engaging, and shareable. Add local cultural references.
        
        Original: {raw_content[:1500]}
        
        Rewritten version:""",
        
        'sports': f"""Rewrite this sports news focusing on African players and local leagues.
        Make it exciting for East African sports fans.
        
        Original: {raw_content[:1500]}
        
        Rewritten version:""",
        
        'business': f"""Rewrite this business news highlighting opportunities for African entrepreneurs.
        Add actionable insights for East African readers.
        
        Original: {raw_content[:1500]}
        
        Rewritten version:"""
    }
    
    prompt = prompts.get(category, f"Rewrite this news for African audience: {raw_content[:1500]}")
    
    try:
        response = model.generate_content(prompt)
        return response.text if response.text else raw_content
    except Exception as e:
        logger.error(f"AI Rewrite Error: {e}")
        return raw_content

def generate_seo_tags(title, content):
    """Generate SEO-friendly tags using AI"""
    if not model:
        return "news, africa, trending, lifestyle"
    
    prompt = f"""Generate 5 comma-separated SEO keywords for this article (African context):
    Title: {title}
    Content: {content[:200]}
    
    Keywords (only comma-separated, no extra text):"""
    
    try:
        response = model.generate_content(prompt)
        tags = response.text.strip()
        if not tags or len(tags) < 5:
            return "news, africa, trending, lifestyle"
        # Clean up tags
        tags = tags.replace('\n', '').replace('"', '')
        return tags[:200]
    except Exception as e:
        logger.error(f"SEO Tag Error: {e}")
        return "news, africa, trending, lifestyle"

def summarize_for_africa(content, language='en'):
    """Generate a 3-sentence summary in English or Swahili"""
    if not model:
        return content[:300] + "..."
    
    if language == 'sw':
        prompt = f"""Summarize this news in 3 short Swahili sentences for Tanzanian and Kenyan readers.
        Use simple, conversational Swahili.
        
        Article: {content[:1500]}
        
        Muhtasari wa Kiswahili (sentensi 3):"""
    else:
        prompt = f"""Summarize this news in 3 short, engaging sentences for African readers.
        Focus on key points that matter to East African audiences.
        
        Article: {content[:1500]}
        
        Summary (3 sentences):"""
    
    try:
        response = model.generate_content(prompt)
        summary = response.text.strip()
        if summary and len(summary) > 20:
            return summary
        return content[:300] + "..."
    except Exception as e:
        logger.error(f"Summary Error: {e}")
        return content[:300] + "..."

def translate_to_swahili(content):
    """Translate content to Swahili"""
    if not model:
        return content
    
    prompt = f"""Translate this article to Swahili for East African readers.
    Keep the meaning accurate and natural.
    
    Article: {content[:1500]}
    
    Swahili translation:"""
    
    try:
        response = model.generate_content(prompt)
        return response.text.strip() if response.text else content
    except Exception as e:
        logger.error(f"Translation Error: {e}")
        return content