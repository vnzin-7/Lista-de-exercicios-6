# config/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # --- INTEGRAÇÃO DOS APPS ---
    # Rota base: http://.../clientes/ será gerenciada por core/urls.py
    path('clientes/', include('core.urls')),    
    
    # Rota base: http://.../pedidos/ será gerenciada por pedidos/urls.py
    path('pedidos/', include('pedidos.urls')),  
]