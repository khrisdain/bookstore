from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("books/<int:book_id>/", views.book_detail, name="book_detail"),
    path("books/add/", views.add_book, name="add_book"),
    path("books/<int:book_id>/edit/", views.edit_book, name="edit_book"),
    path("books/<int:book_id>/delete/", views.delete_book, name="delete_book"),
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
]
