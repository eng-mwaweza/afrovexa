from django.urls import path
from . import views

urlpatterns = [
    path('', views.BlogPostListAPIView.as_view(), name='blog-list'),
    path('categories/', views.BlogCategoryListAPIView.as_view(), name='blog-categories'),
    path('<slug:slug>/', views.BlogPostDetailAPIView.as_view(), name='blog-detail'),
    path('<slug:slug>/like/', views.like_blog_post, name='blog-like'),
    path('<slug:slug>/comments/', views.BlogCommentCreateAPIView.as_view(), name='blog-comments'),
]