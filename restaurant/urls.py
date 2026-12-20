from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path("platos/", views.preciorden, name="platos"),
    path("meseros/", views.nacionalidades, name="meseros"),
    path("cantidad-pedidos/", views.cantidadpedidos, name="pedidos"),
    path("pedidos/", views.PedidoListView.as_view(), name="pedido_list"),
    path("pedidos/<int:pk>/", views.PedidoDetailView.as_view(), name="pedido_detail"),
]
