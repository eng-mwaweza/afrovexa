from django.urls import path
from . import views

urlpatterns = [
    path('settings/', views.social_settings, name='social-settings'),
    path('post/<int:post_id>/', views.manual_post_to_social, name='manual-post'),
    path('history/', views.social_post_history, name='social-history'),
]