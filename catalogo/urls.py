#conectar URLs con clas vistas que creemos
from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('libros/', views.lista_libros, name='lista_libros'),
    path('libros/disponibles/', views.libros_disponibles,
        name='libros_disponibles'),
    path('sugerir/', views.sugerir, name='sugerir'),
    path('sugerir/gracias/', views.gracias, name='gracias'),
    path('api/libros/', views.api_libros, name='api_libros'),
    path('libros/<int:pk>/', views.detalle_libro, name='detalle_libro'), 
    path('repaso4/clasicos/', views.clasicos, name='clasicos'),   
    path('calculadora/', views.calculadora, name='calculadora'),
]