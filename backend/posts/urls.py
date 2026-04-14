from django.urls import path
from . import views

urlpatterns = [
    path('', views.PostListAPIView.as_view(), name='post-list'),
    path('featured/', views.featured_posts, name='featured-posts'),
    path('<slug:slug>/', views.PostDetailAPIView.as_view(), name='post-detail'),
    path('<slug:slug>/comments/', views.CommentListCreateAPIView.as_view(), name='comments'),
]