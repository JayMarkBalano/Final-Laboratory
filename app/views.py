from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import BlogPost, Categorie, Author, ContactMessage, Like

# -------------------------
# Home & About
# -------------------------
class HomePageView(TemplateView):
    template_name = 'app/home.html'

class AboutPageView(TemplateView):
    template_name = 'app/about.html'

# -------------------------
# BlogPost Views
# -------------------------
class BlogListView(ListView):
    model = BlogPost
    context_object_name = "posts"
    template_name = 'app/blog_list.html'

class BlogDetailView(DetailView):
    model = BlogPost
    context_object_name = 'post'
    template_name = 'app/blog_detail.html'

class BlogCreateView(CreateView):
    model = BlogPost
    fields = ['title', 'author', 'content', 'image']
    template_name = 'app/blog_create.html'
    success_url = reverse_lazy('blog')

class BlogUpdateView(UpdateView):
    model = BlogPost
    fields = ['title', 'author', 'content', 'image']
    template_name = 'app/blog_update.html'
    success_url = reverse_lazy('blog')


class BlogDeleteView(DeleteView):
    model = BlogPost
    template_name = 'app/blog_delete.html'
    success_url = reverse_lazy('blog')

# -------------------------
# Categorie Views
# -------------------------
class CategorieListView(ListView):
    model = Categorie
    context_object_name = 'categories'
    template_name = 'app/categorie_list.html'

class CategorieDetailView(DetailView):
    model = Categorie
    context_object_name = 'category'
    template_name = 'app/categorie_detail.html'

class CategorieCreateView(CreateView):
    model = Categorie
    fields = ['name', 'description']
    template_name = 'app/categorie_create.html'

class CategorieUpdateView(UpdateView):
    model = Categorie
    fields = ['name', 'description']
    template_name = 'app/categorie_update.html'

class CategorieDeleteView(DeleteView):
    model = Categorie
    template_name = 'app/categorie_delete.html'
    success_url = reverse_lazy('categorie_list')

# -------------------------
# Author Views
# -------------------------
class AuthorListView(ListView):
    model = Author
    context_object_name = 'authors'
    template_name = 'app/author_list.html'

class AuthorDetailView(DetailView):
    model = Author
    context_object_name = 'author'
    template_name = 'app/author_detail.html'

class AuthorCreateView(CreateView):
    model = Author
    fields = ['first_name', 'last_name', 'email', 'password', 'bio', 'profile_picture', 'is_active']
    template_name = 'app/author_create.html'

class AuthorUpdateView(UpdateView):
    model = Author
    fields = ['first_name', 'last_name', 'email', 'password', 'bio', 'profile_picture', 'is_active']
    template_name = 'app/author_update.html'

class AuthorDeleteView(DeleteView):
    model = Author
    template_name = 'app/author_delete.html'
    success_url = reverse_lazy('author_list')

# -------------------------
# ContactMessage Views
# -------------------------
class ContactMessageListView(ListView):
    model = ContactMessage
    context_object_name = 'messages'
    template_name = 'app/contact_list.html'

class ContactMessageDetailView(DetailView):
    model = ContactMessage
    context_object_name = 'message'
    template_name = 'app/contact_detail.html'

class ContactMessageCreateView(CreateView):
    model = ContactMessage
    fields = ['name', 'email', 'message', 'user']
    template_name = 'app/contact_create.html'

class ContactMessageDeleteView(DeleteView):
    model = ContactMessage
    template_name = 'app/contact_delete.html'
    success_url = reverse_lazy('contact_list')

# -------------------------
# Like Views
# -------------------------
class LikeListView(ListView):
    model = Like
    context_object_name = 'likes'
    template_name = 'app/like_list.html'

class LikeDetailView(DetailView):
    model = Like
    context_object_name = 'like'
    template_name = 'app/like_detail.html'

class LikeCreateView(CreateView):
    model = Like
    fields = ['post', 'author']
    template_name = 'app/like_create.html'

class LikeDeleteView(DeleteView):
    model = Like
    template_name = 'app/like_delete.html'
    success_url = reverse_lazy('like_list')
