"""URL configuration for the Blog project."""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),  # Django admin: create superuser & initial posts
    path("", include("blogs.urls")),  # Public pages, authoring and authentication
]
