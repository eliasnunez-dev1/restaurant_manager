from django.db import models
from django.db.models.fields import PositiveIntegerField

# Create your models here.

class Mesero(models.Model):
    nombre = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=50)
    edad = models.PositiveIntegerField(unique=False)


    def __str__(self):
        return '{}, {} años'.format(self.nombre, self.edad)

class Plato(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=8,decimal_places=2)



    def __str__(self):
        return self.nombre



class Comensal(models.Model):
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=100)
    DNI = models.CharField(max_length=8, unique=True)

    def __str__(self):
        return self.nombre


class Pedido(models.Model):
    fecha = models.DateTimeField()
    comensal = models.ForeignKey(Comensal, on_delete=models.CASCADE)
    mesero = models.ForeignKey(Mesero, on_delete=models.CASCADE)
    plato = models.ForeignKey(Plato, on_delete=models.CASCADE)

