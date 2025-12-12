from django.conf import settings
from django.db import models
from django.core.validators import EmailValidator
from django.utils import timezone


class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='blog_images/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    # Link each post to an Author (your custom model)
    author = models.ForeignKey(
        'Author',
        on_delete=models.CASCADE,
        related_name='posts'
    )

    def __str__(self):
        return self.title


class Categorie(models.Model):   # renamed for consistency
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Author(models.Model):
    author_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100, verbose_name="First Name")
    last_name = models.CharField(max_length=100, verbose_name="Last Name")
    email = models.EmailField(
        max_length=255,
        unique=True,
        validators=[EmailValidator()],
        verbose_name="Email Address"
    )
    password = models.CharField(max_length=128, blank=True, null=True)
    bio = models.TextField(blank=True, null=True, verbose_name="Biography")
    profile_picture = models.URLField(
        max_length=500,
        blank=True,
        null=True,
        verbose_name="Profile Picture URL"
    )
    joined_date = models.DateTimeField(default=timezone.now, verbose_name="Date Joined")
    is_active = models.BooleanField(default=True, verbose_name="Active Status")

    class Meta:
        db_table = 'author'
        ordering = ['-joined_date']
        verbose_name = 'Author'
        verbose_name_plural = 'Authors'

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

    def get_post_count(self):
        return self.posts.count()


class ContactMessage(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)
    # Use Django’s built-in user model here
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def __str__(self):
        return f"Message from {self.name}"


class Like(models.Model):
    like_id = models.AutoField(primary_key=True)
    post = models.ForeignKey(
        BlogPost,
        on_delete=models.CASCADE,
        related_name='likes',
        verbose_name="Post"
    )
    # Point to your custom Author model
    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE,
        related_name='likes',
        verbose_name="Author"
    )
    created_date = models.DateTimeField(default=timezone.now, verbose_name="Date Liked")

    def __str__(self):
        return f"Like by {self.author} on {self.post}"





"""
from django.db import models
from django.urls import reverse


class Post(models.Model):
    title = models.CharField(max_length=100)
    author = models.ForeignKey("auth.User", on_delete=models.CASCADE)
    body = models.TextField()

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("blog_detail", kwargs={"pk": self.pk})
"""