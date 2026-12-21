from django.urls import path
from . import views

urlpatterns = [
    path('favorito/', views.pagina, name='repaso12'),
    path('elegir/<int:pk>/', views.elegir, name='elegir'),
    path('olvidar/', views.olvidar, name='olvidar'),
]

