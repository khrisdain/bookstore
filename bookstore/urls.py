"""bookstore URL Configuration

All non-admin routes are delegated to the books app.
"""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("books.api.urls")),
    path("", include("books.urls")),
]
