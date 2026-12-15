from django.contrib.auth.models import User
from django.db import models

# Create your models here.
class Categoria(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Etiqueta(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

class Evento(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    lugar = models.CharField(max_length=150)
    categoria = models.ForeignKey(
        Categoria, 
        on_delete=models.PROTECT, 
        related_name='eventos',
        null=True,
        blank=True
    )
    etiquetas = models.ManyToManyField(
        Etiqueta, 
        blank=True,
        related_name='eventos'
    )
    organizador = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name='eventos_organizados'
    )

    def __str__(self):
        return self.titulo