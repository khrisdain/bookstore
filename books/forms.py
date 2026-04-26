from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Book


# Tailwind utility classes shared by every form input.
TW_INPUT = (
    "block w-full rounded-md border border-gray-300 bg-white px-3 py-2 text-gray-900 "
    "placeholder-gray-400 shadow-sm focus:border-indigo-500 focus:outline-none "
    "focus:ring-2 focus:ring-indigo-500"
)


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "author", "year", "rating", "description"]
        widgets = {
            "title": forms.TextInput(attrs={"class": TW_INPUT, "placeholder": "Book title"}),
            "author": forms.TextInput(attrs={"class": TW_INPUT, "placeholder": "Author name"}),
            "year": forms.NumberInput(attrs={"class": TW_INPUT, "placeholder": "e.g. 2024"}),
            "rating": forms.NumberInput(
                attrs={"class": TW_INPUT, "placeholder": "0.0 - 5.0", "step": "0.1"}
            ),
            "description": forms.Textarea(
                attrs={"class": TW_INPUT, "rows": 5, "placeholder": "Short description"}
            ),
        }


class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={"class": TW_INPUT, "placeholder": "you@example.com"}),
    )

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].widget.attrs.update(
            {"class": TW_INPUT, "placeholder": "Choose a username"}
        )
        self.fields["password1"].widget.attrs.update(
            {"class": TW_INPUT, "placeholder": "Password"}
        )
        self.fields["password2"].widget.attrs.update(
            {"class": TW_INPUT, "placeholder": "Confirm password"}
        )


class LoginForm(forms.Form):
    username = forms.CharField(
        widget=forms.TextInput(attrs={"class": TW_INPUT, "placeholder": "Username"})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={"class": TW_INPUT, "placeholder": "Password"})
    )
