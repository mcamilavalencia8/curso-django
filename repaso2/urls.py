from django.urls import path
from . import views
urlpatterns = [
path('acerca/', views.acerca),
path('horario/', views.horario),
]