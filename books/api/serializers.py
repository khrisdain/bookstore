from rest_framework import serializers

from books.models import Book


class BookSerializer(serializers.ModelSerializer):
    posted_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Book
        fields = [
            "id",
            "title",
            "author",
            "year",
            "rating",
            "description",
            "posted_by",
            "created_at",
            "updated_at",
        ]
