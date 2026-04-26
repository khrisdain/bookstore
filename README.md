# CPAN 214 — Bookstore Final Project

A Django bookstore application with user authentication, full CRUD on books,
and a Django REST Framework API. Templates use Tailwind CSS via CDN (no build step).

## Project structure

```
bookstore/
├── manage.py
├── requirements.txt
├── README.md
├── bookstore/                # Project package
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── books/                    # App
    ├── __init__.py
    ├── apps.py
    ├── admin.py
    ├── models.py
    ├── forms.py
    ├── views.py
    ├── urls.py
    ├── migrations/
    │   └── __init__.py
    ├── templates/
    │   └── books/
    │       ├── layout.html
    │       ├── _form_field.html
    │       ├── index.html
    │       ├── book_detail.html
    │       ├── add_book.html
    │       ├── edit_book.html
    │       ├── delete_book.html
    │       ├── register.html
    │       └── login.html
    └── api/                  # DRF api
        ├── __init__.py
        ├── serializers.py
        ├── views.py
        └── urls.py
```

## Setup

1. Create and activate a virtual environment:

   **macOS / Linux**

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

   **Windows**

   ```bat
   python -m venv venv
   venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Apply database migrations:

   ```bash
   python manage.py makemigrations books
   python manage.py migrate
   ```

4. Create a superuser (so you can access `/admin/`):

   ```bash
   python manage.py createsuperuser
   ```

5. Run the development server:

   ```bash
   python manage.py runserver
   ```

   Then open http://127.0.0.1:8000/

## Routes

### Web (HTML)

| URL                        | View          | Description                                  |
| -------------------------- | ------------- | -------------------------------------------- |
| `/`                        | `index`       | Homepage — list of all books                 |
| `/books/<id>/`             | `book_detail` | Book detail page                             |
| `/books/add/`              | `add_book`    | Add a new book (login required)              |
| `/books/<id>/edit/`        | `edit_book`   | Edit a book (only the user who posted it)    |
| `/books/<id>/delete/`      | `delete_book` | Delete a book (only the user who posted it)  |
| `/register/`               | `register`    | User registration                            |
| `/login/`                  | `login`       | User login                                   |
| `/logout/`                 | `logout`      | User logout                                  |
| `/admin/`                  | Django admin  | Manage books (superuser only)                |

### API (Django REST Framework)

| URL                | Method | Description                       |
| ------------------ | ------ | --------------------------------- |
| `/api/`            | GET    | List of all available API routes  |
| `/api/books/`      | GET    | Returns all books (JSON array)    |
| `/api/books/<id>/` | GET    | Returns a single book (JSON)      |

You can browse them in your browser thanks to DRF's browsable API renderer.

## Rubric coverage

| Rubric item                                          | Where it lives                                   |
| ---------------------------------------------------- | ------------------------------------------------ |
| Bookstore project + installed books app              | `bookstore/settings.py`, `books/apps.py`         |
| Layout, homepage, book detail pages                  | `books/templates/books/layout.html`, `index.html`, `book_detail.html` |
| Book model + admin                                   | `books/models.py`, `books/admin.py`              |
| Restricted add/edit/delete                           | `books/views.py` (`@login_required` + ownership check) |
| User registration, login, logout                     | `books/views.py`, `register.html`, `login.html`  |
| DRF serialized book + routes                         | `books/api/`                                     |
| Error & exception handling                           | `Http404` in `book_detail`, form validation, ownership messages, DRF 404 in `getBook`, `non_field_errors` in templates |

## Notes

- Tailwind is loaded via the Play CDN (`https://cdn.tailwindcss.com`) inside `layout.html`,
  so no build step or `npm install` is required.
- SQLite is used as the database (`db.sqlite3` is created on first migrate).
- `LOGIN_URL`, `LOGIN_REDIRECT_URL`, and `LOGOUT_REDIRECT_URL` are configured in
  `settings.py` so `@login_required` redirects work out of the box.
