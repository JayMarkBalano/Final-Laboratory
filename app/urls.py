from django.urls import path
from .views import (
    HomePageView, AboutPageView, BlogListView,
    BlogDetailView, BlogCreateView, BlogUpdateView, BlogDeleteView
)

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('blog/', BlogListView.as_view(), name='blog'),
    path('blog/<int:pk>/', BlogDetailView.as_view(), name='blog_detail'),  # trailing slash
    path('blog/create/', BlogCreateView.as_view(), name='blog_create'),    # trailing slash
    path('blog/<int:pk>/edit/', BlogUpdateView.as_view(), name='blog_update'),  # trailing slash
    path('blog/<int:pk>/delete/', BlogDeleteView.as_view(), name='blog_delete'),# trailing slash
]
