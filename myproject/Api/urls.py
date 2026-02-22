from . import views
from django.urls import path



urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('posts/', views.posts_list, name='posts_list'),
    path('<slug:slug>/', views.post_page, name='post_page'),
]