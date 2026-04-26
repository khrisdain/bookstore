from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookForm, LoginForm, RegisterForm
from .models import Book


# ---------- Public views ----------

def index(request):
    """Homepage: list of all books."""
    books = Book.objects.all()
    return render(request, "books/index.html", {"books": books})


def book_detail(request, book_id):
    """Show a single book by id."""
    try:
        book = Book.objects.get(pk=book_id)
    except Book.DoesNotExist:
        raise Http404("Book not found")
    return render(request, "books/book_detail.html", {"book": book})


# ---------- Book CRUD (auth-protected) ----------

@login_required
def add_book(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            book.posted_by = request.user
            book.save()
            messages.success(request, "Book added successfully.")
            return redirect("book_detail", book_id=book.pk)
    else:
        form = BookForm()
    return render(request, "books/add_book.html", {"form": form})


@login_required
def edit_book(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    if book.posted_by_id != request.user.id:
        messages.error(request, "You can only edit books you posted.")
        return redirect("book_detail", book_id=book.pk)

    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, "Book updated successfully.")
            return redirect("book_detail", book_id=book.pk)
    else:
        form = BookForm(instance=book)
    return render(request, "books/edit_book.html", {"form": form, "book": book})


@login_required
def delete_book(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    if book.posted_by_id != request.user.id:
        messages.error(request, "You can only delete books you posted.")
        return redirect("book_detail", book_id=book.pk)

    if request.method == "POST":
        book.delete()
        messages.success(request, "Book deleted.")
        return redirect("index")
    return render(request, "books/delete_book.html", {"book": book})


# ---------- Auth views ----------

def register(request):
    if request.user.is_authenticated:
        return redirect("index")
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Welcome, {user.username}!")
            return redirect("index")
    else:
        form = RegisterForm()
    return render(request, "books/register.html", {"form": form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect("index")
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {user.username}!")
                return redirect("index")
            form.add_error(None, "Invalid username or password.")
    else:
        form = LoginForm()
    return render(request, "books/login.html", {"form": form})


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("index")
