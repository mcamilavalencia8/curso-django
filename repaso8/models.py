from django.db import models
class Reserva(models.Model):
    titulo_libro = models.CharField(max_length=100)
    nombre = models.CharField(max_length=100)
    fecha = models.DateTimeField()

    def __str__(self):
        return self.nombre+ " - " + self.titulo_libro