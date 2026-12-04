from django.contrib import admin
from .models import Categoria, Gorra


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'descripcion')
    search_fields = ('nombre',)


@admin.register(Gorra)
class GorraAdmin(admin.ModelAdmin):
    list_display = ('id', 'marca', 'nombre', 'categoria', 'talla', 'color', 'precio', 'stock')
    list_filter = ('categoria', 'marca', 'talla')
    search_fields = ('nombre', 'marca', 'color')