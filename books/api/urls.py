from django.urls import path

from . import views

urlpatterns = [
    path("", views.getRoutes, name="api-routes"),
    path("books/", views.getBooks, name="api-books"),
    path("books/<int:pk>/", views.getBook, name="api-book-detail"),
]
