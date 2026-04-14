import google.generativeai as genai
from django.conf import settings
import os

# Configure Gemini
genai.configure(api_key=settings.GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-pro')

def rewrite_for_afrovexa(raw_content, category):
    """Rewrite scraped content uniquely for Afrovexa audience"""
    
    prompts = {
        'tech': f"Rewrite this tech news for an African tech entrepreneur audience. Add local context and make it engaging: {raw_content}",
        'entertainment': f"Rewrite this entertainment news for East African youth. Make it viral and engaging: {raw_content}",
        'sports': f"Rewrite this sports news focusing on African players and local leagues: {raw_content}",
        'business': f"Rewrite this business news highlighting opportunities for African startups: {raw_content}"
    }
    
    prompt = prompts.get(category, f"Rewrite this news uniquely for Afrovexa platform: {raw_content}")
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"AI Error: {e}")
        return raw_content

def generate_seo_tags(title, content):
    """Generate SEO-friendly tags using AI"""
    prompt = f"Generate 5 comma-separated SEO tags for this article: Title: {title}, Content preview: {content[:200]}"
    
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except:
        return "news, africa, trending, lifestyle, entertainment"