from django.contrib import admin
from .models import Categorie, BlogPost, ContactMessage, Author, Like

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('email', 'message', 'sent_at')  # Ipakita yung email at iba pang info
    readonly_fields = ('email', 'name', 'user', 'sent_at')  # Para di ma-edit sa admin

    def has_add_permission(self, request):
        # Hindi pwede mag-add ng new contact message via admin
        return False

admin.site.register(Categorie)
admin.site.register(BlogPost)
admin.site.register(Author)
admin.site.register(Like)
