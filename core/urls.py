from django.urls import path
from .views import (
    HomeView,
    ArticleCreateView,
    ArticleUpdateView,
    ArticleDeleteView,
    ProfilePublicView,
    ProfileEditView,
    ArticleDetailView,
)

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("articulo/nuevo/", ArticleCreateView.as_view(), name="article_create"),
    path("articulo/<int:pk>/editar/", ArticleUpdateView.as_view(), name="article_update"),
    path("articulo/<int:pk>/eliminar/", ArticleDeleteView.as_view(), name="article_delete"),
    path("articulo/<int:pk>/", ArticleDetailView.as_view(), name="article_detail"),
    path("perfil/editar/", ProfileEditView.as_view(), name="profile_edit"),
    path("perfil/<slug:username>/", ProfilePublicView.as_view(), name="profile_public"),
]
