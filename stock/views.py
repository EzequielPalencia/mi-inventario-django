from django.shortcuts import render
from .models import Producto  # Importamos la "memoria"

def lista_inventario(request):
    # 1. Consultamos la base de datos
    productos = Producto.objects.all() 
    
    # 2. Enviamos los datos a un archivo visual (Template)
    return render(request, 'stock/Inventario.html', {'productos': productos})