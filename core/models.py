from django.contrib.auth.models import AbstractUser
from django.db import models
from django.urls import reverse


class User(AbstractUser):
    avatar_url = models.URLField(
        "Avatar URL",
        blank=True,
        help_text="URL de la imagen de perfil del usuario.",
    )
    about_me = models.TextField(
        "About me",
        blank=True,
        help_text="Descripción breve que aparece en el perfil público.",
    )
    website_url = models.URLField(
        "Sitio web",
        blank=True,
        help_text="Página web personal del usuario.",
    )

    def get_absolute_url(self):
        return reverse("profile_public", kwargs={"username": self.username})

    def __str__(self):
        return self.username


class Article(models.Model):
    title = models.CharField("Título", max_length=250)
    content = models.TextField("Contenido")
    created_at = models.DateTimeField("Fecha de creación", auto_now_add=True)
    updated_at = models.DateTimeField("Última actualización", auto_now=True)
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="articles",
        verbose_name="Autor",
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Artículo"
        verbose_name_plural = "Artículos"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("home")
