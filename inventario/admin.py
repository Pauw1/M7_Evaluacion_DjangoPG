from django.contrib import admin
from .models import Producto, Categoria, Etiqueta, DetalleProducto

# Configuración para ver los Productos con columnas ordenadas
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'categoria') # Muestra estas columnas en la tabla
    search_fields = ('nombre',) # Agrega una barra de búsqueda
    list_filter = ('categoria',) # Agrega un filtro lateral por categoría

# Registro de modelos
admin.site.register(Producto, ProductoAdmin)
admin.site.register(Categoria)
admin.site.register(Etiqueta)
admin.site.register(DetalleProducto)