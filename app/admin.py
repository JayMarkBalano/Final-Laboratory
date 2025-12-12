from django.contrib import admin
from .models import Categorie, BlogPost, ContactMessage, Author, Like

admin.site.register(Categorie)
admin.site.register(BlogPost)
admin.site.register(ContactMessage)
admin.site.register(Author)
admin.site.register(Like)


