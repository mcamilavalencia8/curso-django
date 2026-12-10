from django.urls import path
from . import views

urlpatterns = [
    path('reserva/', views.reservar, name='reservar'),
    path('confirmacion/', views.confirmacion, name='confirmacion_reserva'),
]