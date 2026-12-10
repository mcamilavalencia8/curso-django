from django.contrib import admin
from .models import Autor
from .models import Sugerencia
from .models import Libro
# Register your models here.
admin.site.register(Libro)
admin.site.register(Sugerencia)
admin.site.register(Autor)