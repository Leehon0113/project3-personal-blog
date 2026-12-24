"""Admin registration so a superuser can add initial posts on the admin site."""
from django.contrib import admin

from .models import BlogPost


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "date_added")
    list_filter = ("owner", "date_added")
    search_fields = ("title", "text")
    readonly_fields = ("date_added",)

    def save_model(self, request, obj, form, change):
        """When a superuser adds a post in /admin/, attach them as its owner."""
        if not obj.owner_id:
            obj.owner = request.user
        super().save_model(request, obj, form, change)
