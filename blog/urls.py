from blog.views import BlogListView, BlogDetailView

from django.urls import path

urlpatterns = [
    path('', BlogListView.as_view(), name='blog_list'),
    path('blogs/<int:pk>/', BlogDetailView.as_view(), name='blog_detail'),
]