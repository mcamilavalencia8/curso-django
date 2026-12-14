from django.contrib import admin
from .models import Autor, Genero, Libro, Sugerencia
# Register your models here.
admin.site.register(Libro)
admin.site.register(Sugerencia)
admin.site.register(Autor)
admin.site.register(Genero)

#Practica 10
@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    filter_horizontal = ('generos',)