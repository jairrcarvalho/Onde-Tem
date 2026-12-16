from django.contrib import admin
from .models import Categoria, Comercio

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nome", "ativa")
    list_editable = ("ativa",)
    prepopulated_fields = {"slug": ("nome",)}

@admin.register(Comercio)
class ComercioAdmin(admin.ModelAdmin):
    list_display = ("nome", "categoria", "cidade", "aprovado", "destaque")
    list_filter = ("aprovado", "destaque", "categoria", "cidade")
    search_fields = ("nome", "endereco", "bairro", "telefone")
    list_editable = ("aprovado", "destaque")
