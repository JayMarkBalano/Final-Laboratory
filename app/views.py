from django.shortcuts import render, redirect
from django.views.generic import TemplateView, ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import BlogPost, Categorie, Author, ContactMessage, Like
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView
from django.contrib.auth import login
from .forms import BlogPostForm, SignUpForm
from django.contrib import messages
from django.http import Http404
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required

# -------------------------
# Home & About
# -------------------------
class HomePageView(TemplateView):
    template_name = 'app/blog_list.html'

class AboutPageView(TemplateView):
    template_name = 'app/about.html'

# -------------------------
# BlogPost Views
# -------------------------
class BlogListView(ListView):
    model = BlogPost
    context_object_name = "posts"
    template_name = 'app/blog_list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Categorie.objects.all()
        return context

class BlogDetailView(DetailView):
    model = BlogPost
    context_object_name = 'post'
    template_name = 'app/blog_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        user = self.request.user
        post = self.object

        context['liked'] = False

        if user.is_authenticated:
            author = user.author_profile
            context['liked'] = Like.objects.filter(
                post=post,
                author=author
            ).exists()

        return context


class BlogCreateView(LoginRequiredMixin, CreateView):
    model = BlogPost
    form_class = BlogPostForm
    template_name = 'app/blog_create.html'
    success_url = reverse_lazy('blog')

    def form_valid(self, form):
        # Get or create Author profile
        author_obj, created = Author.objects.get_or_create(
            user=self.request.user,
            defaults={
                'first_name': self.request.user.first_name or self.request.user.username,
                'last_name': self.request.user.last_name or '',
                'bio': '',
                'is_active': True
            }
        )
        form.instance.author = author_obj
        return super().form_valid(form)


class BlogUpdateView(LoginRequiredMixin, UpdateView):
    model = BlogPost
    form_class = BlogPostForm
    template_name = 'app/blog_update.html'
    success_url = reverse_lazy('blog')

    def get_queryset(self):
        try:
            author = Author.objects.get(user=self.request.user)
        except Author.DoesNotExist:
            # Kung walang author profile, walang post na ma-edit
            return BlogPost.objects.none()
        return BlogPost.objects.filter(author=author)


class BlogDeleteView(LoginRequiredMixin, DeleteView):
    model = BlogPost
    template_name = 'app/blog_delete.html'
    success_url = reverse_lazy('blog')

    def get_queryset(self):
        try:
            author = Author.objects.get(user=self.request.user)
        except Author.DoesNotExist:
            return BlogPost.objects.none()
        return BlogPost.objects.filter(author=author)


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
class ContactMessageCreateView(LoginRequiredMixin, CreateView):
    model = ContactMessage
    fields = ['message']
    template_name = 'app/contact_create.html'
    success_url = reverse_lazy('blog')

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.name = self.request.user.get_full_name() or self.request.user.username
        form.instance.email = self.request.user.email
        return super().form_valid(form)


# -------------------------
# Like Views
# -------------------------

@login_required
def toggle_like(request, post_id):
    post = get_object_or_404(BlogPost, id=post_id)
    author = request.user.author_profile

    like, created = Like.objects.get_or_create(
        post=post,
        author=author
    )

    if not created:
        # Kung naka-like na → wag na ulit
        messages.info(request, "Naka-like ka na sa post na ito.")

    return redirect('blog_detail', pk=post.id)

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():

            # 1️⃣ Create User
            user = form.save(commit=False)
            user.first_name = user.username
            user.save()

            # 2️⃣ Create Author
            author = Author.objects.create(
                user=user,
                first_name=user.first_name,
                last_name=user.last_name or '',
                bio='',
                is_active=True
            )

            # 3️⃣ AUTO CREATE ContactMessage 🔥🔥🔥
            ContactMessage.objects.create(
                user=user,
                name=author.get_full_name(),
                email=user.email,
                message="Auto-created on signup"
            )

            # 4️⃣ Login user
            login(request, user)
            return redirect('blog')
    else:
        form = SignUpForm()

    return render(request, 'app/signup.html', {'form': form})


class CustomLoginView(LoginView):
    template_name = 'app/login.html'
