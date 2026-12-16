from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("categoria/<slug:slug>/", views.categoria, name="categoria"),
    path("comercio/<int:pk>/", views.detalhes, name="detalhes"),
    path("cadastrar-comercio/", views.solicitar_cadastro, name="solicitar_cadastro"),
]
