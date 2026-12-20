from django.db.models.base import Model
from django.shortcuts import render
from .models import Plato
from .models import Comensal
from .models import Pedido
from .models import Mesero
from django.http import HttpResponse
from django.views.generic import ListView
from django.views.generic import DetailView
from .models import Pedido

# Create your views here.

def inicio(request):
    return HttpResponse('Bievenido a la aplicación del restaurante')

def preciorden(request):
    Subconjunto = Plato.objects.filter(precio__gt=20).order_by('-precio', 'nombre')
    Seleccion = {"platos": Subconjunto}
    return render(request, "preciorden.html", Seleccion)

def nacionalidades(request):
    Subconjunto2 = Mesero.objects.filter(nacionalidad = 'Peruana')
    Seleccion2 = {"meseros": Subconjunto2}
    return render(request, "nacionalidades.html", Seleccion2)

def cantidadpedidos(request):
    total = Pedido.objects.count()
    Seleccion2 = {"cantidad": total}
    return render(request, "pedidos.html", Seleccion2)

class PedidoListView(ListView):
    model = Pedido
    template_name = "pedido_list.html"
    context_object_name = "pedidos"
    ordering = ["-fecha"]

class PedidoDetailView(DetailView):
    model = Pedido
    template_name = "pedido_detail.html"
    context_object_name = "pedido"