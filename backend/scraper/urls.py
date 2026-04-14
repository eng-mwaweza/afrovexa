from django.urls import path
from . import views

urlpatterns = [
    path('trigger/', views.trigger_scrape, name='trigger-scrape'),
    path('drafts/', views.pending_drafts, name='pending-drafts'),
    path('publish/<int:post_id>/', views.publish_draft, name='publish-draft'),
]