from django.db import models

# Create your models here.


class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    anio = models.PositiveIntegerField()
    precio = models.DecimalField(max_digits=6, decimal_places=2)
    disponible = models.BooleanField(default=True)
    sinopsis = models.TextField(blank=True)

    def __str__(self):
        return self.titulo
