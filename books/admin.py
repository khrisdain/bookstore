from django.contrib import admin

from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "year", "rating", "posted_by", "created_at")
    list_filter = ("year", "rating", "author")
    search_fields = ("title", "author", "description")
    ordering = ("-created_at",)
