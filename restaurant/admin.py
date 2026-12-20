from django.contrib import admin
from .models import Mesero, Plato, Comensal, Pedido
# Register your models here.

admin.site.register([])

@admin.register(Mesero)
class MeseroAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'nacionalidad', 'edad')

@admin.register(Plato)
class PlatoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'precio')


@admin.register(Comensal)
class ComensalAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'apellido', 'DNI')

@admin.register(Pedido)
class Pedido(admin.ModelAdmin):
    list_display = ('id', 'fecha', 'comensal', 'mesero', 'plato')
