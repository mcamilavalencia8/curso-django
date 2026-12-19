from django.shortcuts import render
from catalogo.models import Sugerencia
from django.contrib.auth.decorators import login_required

@login_required
def mi_zona(request):
    total = Sugerencia.objects.count()
    return render(request, 'repaso11/mi_zona.html', {'total': total})