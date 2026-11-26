from django.shortcuts import render
# Vista 1 Acerca
from django.http import HttpResponse
def acerca(request):
    return HttpResponse("La biblioteca es un lugar para leer y aprender")
#Vista 2 horario
def horario(request):
    return HttpResponse("Horario de lunes a viernes de 9:00 a 14:00") 