from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import LoginView
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
    DetailView,
    FormView,
)
from django.core.exceptions import PermissionDenied

from .models import Article, User
from .forms import SignupForm, ArticleForm, ProfileForm


class HomeView(ListView):
    model = Article
    template_name = "core/home.html"
    context_object_name = "articles"
    paginate_by = 10

    def get_queryset(self):
        return Article.objects.select_related("author").order_by("-created_at")


class SignupView(FormView):
    template_name = "core/signup.html"
    form_class = SignupForm
    success_url = reverse_lazy("login")

    def form_valid(self, form):
        form.save()
        messages.success(self.request, "Registro exitoso. Ahora puedes iniciar sesión.")
        return super().form_valid(form)


class ArticleCreateView(LoginRequiredMixin, CreateView):
    model = Article
    form_class = ArticleForm
    template_name = "core/article_form.html"
    login_url = reverse_lazy("login")

    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, "Artículo creado correctamente.")
        return super().form_valid(form)


class ArticleAuthorMixin(UserPassesTestMixin):
    def test_func(self):
        obj = self.get_object()
        return obj.author == self.request.user

    def handle_no_permission(self):
        raise PermissionDenied("No tienes permiso para editar o eliminar este artículo.")


class ArticleUpdateView(LoginRequiredMixin, ArticleAuthorMixin, UpdateView):
    model = Article
    form_class = ArticleForm
    template_name = "core/article_form.html"
    login_url = reverse_lazy("login")

    def form_valid(self, form):
        messages.success(self.request, "Artículo actualizado correctamente.")
        return super().form_valid(form)


class ArticleDeleteView(LoginRequiredMixin, ArticleAuthorMixin, DeleteView):
    model = Article
    template_name = "core/article_confirm_delete.html"
    success_url = reverse_lazy("home")
    login_url = reverse_lazy("login")

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Artículo eliminado correctamente.")
        return super().delete(request, *args, **kwargs)


class ProfilePublicView(DetailView):
    model = User
    template_name = "core/profile_public.html"
    context_object_name = "profile_user"
    slug_field = "username"
    slug_url_kwarg = "username"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["articles"] = self.object.articles.all()
        return context


class ProfileEditView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = ProfileForm
    template_name = "core/profile_edit.html"
    login_url = reverse_lazy("login")

    def get_object(self, queryset=None):
        return self.request.user

    def form_valid(self, form):
        messages.success(self.request, "Perfil actualizado correctamente.")
        return super().form_valid(form)


class ArticleDetailView(DetailView):
    model = Article
    template_name = "core/article_detail.html"
    context_object_name = "article"
