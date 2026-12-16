from django.urls import path
from . import views

urlpatterns = [
    path('generos/', views.indice, name='indice'),
]
