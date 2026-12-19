from django.urls import path
from . import views
urlpatterns = [
    path('mi_zona/', views.mi_zona, name='mi_zona'),
]
