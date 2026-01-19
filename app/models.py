from django.conf import settings
from django.db import models
from django.core.validators import EmailValidator
from django.utils import timezone

# -------------------------
# Author Model
# -------------------------
class Author(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='author_profile'
    )
    first_name = models.CharField(max_length=100, verbose_name="First Name")
    last_name = models.CharField(max_length=100, verbose_name="Last Name", blank=True)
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
        ordering = ['-joined_date']
        verbose_name = 'Author'
        verbose_name_plural = 'Authors'

    def __str__(self):
        return f"{self.first_name} {self.last_name}" if self.last_name else self.first_name

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}" if self.last_name else self.first_name

    def get_post_count(self):
        return self.posts.count()


# -------------------------
# Category Model
# -------------------------
class Categorie(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


# -------------------------
# BlogPost Model
# -------------------------
class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='blog_images/', null=True, blank=True)

    category = models.ForeignKey(
        Categorie,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='posts'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # 🔹 Link to Author, not User
    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE,
        related_name='posts'
    )

    def __str__(self):
        return self.title


# -------------------------
# ContactMessage Model
# -------------------------
class ContactMessage(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='contact_messages'
    )

    def __str__(self):
        # Ipakita lang ang email bilang string representation sa admin at iba pa
        return self.email


# -------------------------
# Like Model
# -------------------------
class Like(models.Model):
    post = models.ForeignKey(
        BlogPost,
        on_delete=models.CASCADE,
        related_name='likes'
    )
    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE,
        related_name='likes'
    )
    created_date = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ('post', 'author')  # 🔥 ONE LIKE PER USER

    def __str__(self):
        return f"{self.author} liked {self.post}"
