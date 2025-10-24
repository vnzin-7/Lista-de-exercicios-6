# pedidos/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # Rota interna 1: Ex: /pedidos/
    path('', views.lista_pedidos, name='lista_pedidos'),
    
    # Rota interna 2: Ex: /pedidos/100/
    path('<int:pedido_id>/', views.detalhe_pedido, name='detalhe_pedido'),
]