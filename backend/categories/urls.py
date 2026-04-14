from django.urls import path
from posts.views import category_list

urlpatterns = [
    path('', category_list, name='category-list'),
]