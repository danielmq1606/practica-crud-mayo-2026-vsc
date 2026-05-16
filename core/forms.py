from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Article


class SignupForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={"placeholder": "Correo electrónico"}))
    avatar_url = forms.URLField(
        required=False,
        widget=forms.URLInput(attrs={"placeholder": "https://example.com/avatar.jpg"}),
    )
    about_me = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={"rows": 4, "placeholder": "Cuéntanos sobre ti..."}),
    )
    website_url = forms.URLField(
        required=False,
        widget=forms.URLInput(attrs={"placeholder": "https://tu-sitio.com"}),
    )

    class Meta:
        model = User
        fields = ["username", "email", "avatar_url", "about_me", "website_url", "password1", "password2"]
        widgets = {
            "username": forms.TextInput(attrs={"placeholder": "Nombre de usuario"}),
        }


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ["title", "content"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Título del artículo"}),
            "content": forms.Textarea(attrs={"rows": 12, "placeholder": "Escribe el contenido del artículo aquí..."}),
        }


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["avatar_url", "about_me", "website_url"]
        widgets = {
            "avatar_url": forms.URLInput(attrs={"placeholder": "https://example.com/avatar.jpg"}),
            "about_me": forms.Textarea(attrs={"rows": 5, "placeholder": "Describe tu perfil para los lectores."}),
            "website_url": forms.URLInput(attrs={"placeholder": "https://tu-sitio.com"}),
        }
