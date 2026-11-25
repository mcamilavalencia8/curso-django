from django.shortcuts import render
# Create your views here.
from django.http import HttpResponse
from .datos import LIBROS
#La vista de la portada
def inicio (request) :
    return HttpResponse(f"Biblioteca — {len(LIBROS)} libros en el catálogo")
#Vista del catalogo/ recorre la lista con bucle for y arma una lista de titulos
def lista_libros(request):
    texto = "<h1>Catálogo</h1><ul>"
    for libro in LIBROS:
        texto += f"<li>{libro['titulo']}</li>"
    texto += "</ul>"
    return HttpResponse(texto)
#Reto adicional Tarea 7
def libros_disponibles(request):
    texto = "<h1>Libros disponibles</h1><ul>"
    for libro in LIBROS:
        if libro["disponible"]:
            texto += f"<li>{libro['titulo']}</li>"
    texto += "</ul>"
    return HttpResponse(texto)
