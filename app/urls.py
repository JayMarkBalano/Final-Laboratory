from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import signup_view, CustomLoginView
from django.conf import settings
from .views import toggle_like
from .views import (
    HomePageView, AboutPageView, BlogListView,
    BlogDetailView, BlogCreateView, BlogUpdateView, BlogDeleteView
)
from django.urls import reverse_lazy

urlpatterns = [
    path('', BlogListView.as_view(), name='home'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('blog/', BlogListView.as_view(), name='blog'),
    path('blog/<int:pk>/', BlogDetailView.as_view(), name='blog_detail'),
    path('blog/create/', BlogCreateView.as_view(), name='blog_create'),
    path('blog/<int:pk>/edit/', BlogUpdateView.as_view(), name='blog_update'),
    path('blog/<int:pk>/delete/', BlogDeleteView.as_view(), name='blog_delete'),
    path('signup/', signup_view, name='signup'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page=settings.LOGOUT_REDIRECT_URL), name='logout'),
]

urlpatterns += [
    path('blog/<int:post_id>/like/', toggle_like, name='toggle_like'),
]

