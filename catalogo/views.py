from django.contrib.auth.decorators import login_required
import time
from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse, JsonResponse
from django.views.decorators.http import require_POST
from .datos import LIBROS
from .forms import SugerenciaForm
from .models import Autor, Genero, Libro, Sugerencia
from django.contrib.auth.forms import UserCreationForm

#La vista inicio de la portada
def inicio(request):
    libros = Libro.objects.all()
    vistos = []
    for pk in reversed(request.session.get('vistos', [])):
        libro = Libro.objects.filter(pk=pk).first()
        if libro:
            vistos.append(libro)
    contexto = {'libros': libros, 'vistos': vistos}
    return render(request, 'catalogo/inicio.html', contexto)

#Vista del catalogo/ recorre la lista con bucle for y arma una lista de titulos/ se reemplaza en la practica 4
def lista_libros(request):
    libros = Libro.objects.select_related('autor')
    libros = libros.prefetch_related('generos')
    return render(
        request,
        'catalogo/lista_libros.html',
        {'libros': libros}
    )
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
            form.save()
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
    libro = get_object_or_404(Libro, pk=pk)
    fichas = request.session.get('fichas_vistas', 0)
    request.session['fichas_vistas'] = fichas + 1

    vistos = request.session.get('vistos', [])
    if libro.pk in vistos:
        vistos.remove(libro.pk)
    vistos.append(libro.pk)
    vistos = vistos[-5:]
    request.session['vistos'] = vistos
    return render(
        request,
        'catalogo/detalle_libro.html',
        {'libro': libro},
)

#Vista de la practica 4 entregable
def clasicos(request):
    clasicos = []
    for libro in LIBROS:
        if libro ['anio'] < 1900:
            clasicos.append (libro) 
    return render(request, 'repaso4/clasicos.html', {'libros': clasicos})

#Vista practica 5
def calculadora (request):
    return render (request, 'repaso5/calculadora.html')

#Practica 7
def api_libros(request):
    time.sleep(2)
    q = request.GET.get('q', '')
    libros = Libro.objects.filter(titulo__icontains=q)
    datos = []
    for libro in libros:
        datos.append({
            'id': libro.id,
            'titulo': libro.titulo,
            'anio': libro.anio,
            'precio': float(libro.precio),
})
    return JsonResponse({'libros': datos})

#PRACTICA 09
def lista_autores(request):
    autores = Autor.objects.all()
    return render(
        request,
        'catalogo/autores.html',
        {'autores': autores},
)
def detalle_autor(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    return render(
        request,
        'catalogo/detalle_autor.html',
        {'autor': autor},
)

#Practica 10
def detalle_genero(request, pk):
    genero = get_object_or_404(Genero, pk=pk)
    return render(
        request,
        'catalogo/detalle_genero.html',
        {'genero': genero},
    )

#Practica 11
@login_required
def lista_sugerencias(request):
        sugerencias = Sugerencia.objects.order_by('-fecha')
        return render(
            request,
            'catalogo/sugerencias.html',
            {'sugerencias': sugerencias},
        )

#Practica11
def crear_cuenta(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'catalogo/crear_cuenta.html', {'form': form})
   
    #Practica 12
@require_POST
def borrar_vistos(request):
    request.session.pop('vistos', None)
    return redirect('inicio')

 #Practica 12/ tema oscuro o claro
def cambiar_tema(request, tema):
    if tema in ('claro', 'oscuro'):
        request.session['tema'] = tema
    return redirect('inicio')