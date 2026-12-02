from django.shortcuts import redirect, render
# Create your views here.
from django.http import Http404, HttpResponse
from .datos import LIBROS
from .forms import SugerenciaForm, RepasoForm
#La vista de la portada
def inicio(request):
    return render(request, 'catalogo/inicio.html', {'libros': LIBROS})
#Vista del catalogo/ recorre la lista con bucle for y arma una lista de titulos/ se reemplaza en la practica 4
def lista_libros(request):
    return render(request, 'catalogo/lista_libros.html', {'libros': LIBROS})
#Reto adicional Tarea 7
def libros_disponibles(request):
    texto = "<h1>Libros disponibles</h1><ul>"
    for libro in LIBROS:
        if libro["disponible"]:
            texto += f"<li>{libro['titulo']}</li>"
    texto += "</ul>"
    return HttpResponse(texto)

#Practica dia 3, nueva vista del formulario
def sugerir(request):
    if request.method == 'POST':
        form = SugerenciaForm(request.POST)
        if form.is_valid():
            return redirect('gracias')
    else:
        form = SugerenciaForm()
    return render(request, 'catalogo/sugerir.html', {'form': form})

#Añadimos el html de gracias
def gracias(request):
    return render(request, 'catalogo/gracias.html')

# Practica entregable
def repaso(request):
    if request.method == 'POST':
        form = RepasoForm(request.POST)
        if form.is_valid():
            return redirect('repaso3_gracias')
    else:
        form = RepasoForm()

    return render(request, 'repaso3/formulario.html', {'form': form})

# El gracias
def gracias_repaso(request):
    return render(request, 'catalogo/gracias.html')

#Vista de la practica 4 punto 4
def detalle_libro(request, pk):
    for libro in LIBROS:
        if libro['id'] == pk:
            return render(
                request,
                'catalogo/detalle_libro.html',
                {'libro': libro},
)
    raise Http404('No existe ese libro')

#Vista de la practica 4 entregable
def clasicos(request):
    clasicos = []
    for libro in LIBROS:
        if libro ['anio'] < 1900:
            clasicos.append (libro) 
    return render(request, 'repaso4/clasicos.html', {'libros': clasicos})