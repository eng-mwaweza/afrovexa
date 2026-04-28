from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from django.conf import settings
from django.conf.urls.static import static
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

def home(request):
    return JsonResponse({
        'message': 'Welcome to Afrovexa API',
        'version': '1.0.0',
        'endpoints': {
            'admin': '/admin/',
            'api': {
                'token': '/api/token/',
                'token_refresh': '/api/token/refresh/',
                'posts': '/api/posts/',
                'blog': '/api/blog/',
                'categories': '/api/categories/',
                'scraper': '/api/scraper/',
            }
        },
        'status': 'running'
    })

urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/posts/', include('posts.urls')),
    path('api/blog/', include('blog.urls')),
    path('api/categories/', include('categories.urls')),
    path('api/scraper/', include('scraper.urls')),
    path('api/social/', include('social.urls')),
    path('ckeditor5/', include('django_ckeditor_5.urls')),  # Add this for CKEditor 5
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)                          