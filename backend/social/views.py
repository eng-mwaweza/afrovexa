from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from .models import SocialPost, SocialSettings
from .auto_poster import SocialMediaAutoPoster
from posts.models import Post

@api_view(['GET', 'POST'])
@permission_classes([IsAdminUser])
def social_settings(request):
    """Get or update social media settings"""
    if request.method == 'GET':
        settings = SocialSettings.objects.all()
        data = [{'platform': s.platform, 'is_active': s.is_active} for s in settings]
        return Response(data)
    
    elif request.method == 'POST':
        platform = request.data.get('platform')
        is_active = request.data.get('is_active', False)
        access_token = request.data.get('access_token', '')
        page_id = request.data.get('page_id', '')
        
        setting, created = SocialSettings.objects.update_or_create(
            platform=platform,
            defaults={
                'is_active': is_active,
                'access_token': access_token,
                'page_id': page_id
            }
        )
        return Response({'status': 'success', 'platform': platform})

@api_view(['POST'])
@permission_classes([IsAdminUser])
def manual_post_to_social(request, post_id):
    """Manually post an article to social media"""
    try:
        post = Post.objects.get(id=post_id, is_published=True)
        platform = request.data.get('platform', 'facebook')
        
        poster = SocialMediaAutoPoster()
        result = poster.auto_post_article(post, platform)
        
        if result:
            return Response({'status': 'success', 'message': f'Posted to {platform}'})
        else:
            return Response({'status': 'error', 'message': 'Failed to post'}, status=400)
            
    except Post.DoesNotExist:
        return Response({'error': 'Post not found'}, status=404)

@api_view(['GET'])
@permission_classes([IsAdminUser])
def social_post_history(request):
    """Get history of social media posts"""
    posts = SocialPost.objects.all()[:50]
    data = [{
        'id': p.id,
        'post_title': p.post.title,
        'platform': p.platform,
        'status': p.status,
        'published_at': p.published_at,
        'post_url': p.post_url
    } for p in posts]
    return Response(data)