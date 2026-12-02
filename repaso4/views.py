from django.http import HttpResponse

def clasicos(request):
    return HttpResponse("Libros clásicos")