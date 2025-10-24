# core/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # Rota interna 1: Ex: /core/
    path('', views.lista_clientes, name='lista_clientes'),
    
    # Rota interna 2: Ex: /core/15/
    path('<int:cliente_id>/', views.detalhe_cliente, name='detalhe_cliente'),
]