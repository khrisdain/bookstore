from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from books.models import Book
from .serializers import BookSerializer


@api_view(["GET"])
def getRoutes(request):
    """List of available API routes."""
    routes = [
        {
            "Endpoint": "/api/",
            "method": "GET",
            "description": "List of all API routes",
        },
        {
            "Endpoint": "/api/books/",
            "method": "GET",
            "description": "Returns an array of all books",
        },
        {
            "Endpoint": "/api/books/<id>/",
            "method": "GET",
            "description": "Returns a single book by id",
        },
    ]
    return Response(routes)


@api_view(["GET"])
def getBooks(request):
    """Return all books."""
    books = Book.objects.all()
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)


@api_view(["GET"])
def getBook(request, pk):
    """Return one book by id."""
    try:
        book = Book.objects.get(pk=pk)
    except Book.DoesNotExist:
        return Response(
            {"detail": "Book not found."},
            status=status.HTTP_404_NOT_FOUND,
        )
    serializer = BookSerializer(book)
    return Response(serializer.data)
