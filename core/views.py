# core/views.py

from django.http import HttpResponse

def lista_clientes(request):
    return HttpResponse("<h1>App Core: Lista de Clientes</h1>")

def detalhe_cliente(request, cliente_id):
    return HttpResponse(f"<h1>App Core: Detalhes do Cliente {cliente_id}</h1>")
