# pedidos/views.py

from django.http import HttpResponse

def lista_pedidos(request):
    return HttpResponse("<h1>App Pedidos: Lista de Pedidos</h1>")

def detalhe_pedido(request, pedido_id):
    return HttpResponse(f"<h1>App Pedidos: Detalhes do Pedido {pedido_id}</h1>")