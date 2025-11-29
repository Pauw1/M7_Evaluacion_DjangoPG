from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto, Categoria, Etiqueta, DetalleProducto
from .forms import ProductoForm, CategoriaForm, EtiquetaForm, DetalleProductoForm
from django.db.models import Q, Count

# --- PAGINA DE INICIO ---
def index(request):
    return render(request, 'index.html')

# --- PRODUCTOS ---
def lista_productos(request):
    # EJERCICIO ORM: Filtros básicos
    query = request.GET.get('q')
    if query:
        # Busca por nombre O por nombre de categoría
        productos = Producto.objects.filter(
            Q(nombre__icontains=query) | 
            Q(categoria__nombre__icontains=query)
        )
    else:
        productos = Producto.objects.all()
    
    # EJERCICIO ORM: Anotación (Contar etiquetas por producto)
    productos = productos.annotate(num_etiquetas=Count('etiquetas'))

    return render(request, 'productos/lista.html', {'productos': productos})

def crear_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            producto = form.save()
            # Opcional: Redirigir a crear detalles inmediatamente
            return redirect('lista_productos')
    else:
        form = ProductoForm()
    return render(request, 'productos/crear.html', {'form': form})

def crear_detalle(request, id):
    producto = get_object_or_404(Producto, id=id)
    if request.method == 'POST':
        form = DetalleProductoForm(request.POST)
        if form.is_valid():
            detalle = form.save(commit=False)
            detalle.producto = producto
            detalle.save()
            return redirect('detalle_producto', id=id)
    else:
        form = DetalleProductoForm()
    return render(request, 'productos/crear.html', {'form': form}) # Reusamos el template de crear

def detalle_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    # Intentamos obtener su detalle si existe
    detalle = getattr(producto, 'detalle', None)
    return render(request, 'productos/detalle.html', {'producto': producto, 'detalle': detalle})

def editar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            return redirect('lista_productos')
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'productos/editar.html', {'form': form, 'producto': producto})

def eliminar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    if request.method == 'POST':
        producto.delete()
        return redirect('lista_productos')
    return render(request, 'productos/eliminar.html', {'producto': producto})

# --- CATEGORIAS (Ejemplo breve) ---
def lista_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'categorias/lista.html', {'categorias': categorias})

def crear_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_categorias')
    else:
        form = CategoriaForm()
    return render(request, 'categorias/formulario.html', {'form': form})

# lógica similar para editar/eliminar Categoría y Etiquetas) ...
# Para ahorrar espacio, uso la misma lógica de productos cambiando el Modelo y Formulario.

# --- CONSULTAS AVANZADAS / SQL RAW 
def consultas_extra(request):
    # SQL Raw: Obtener productos caros
    sql = "SELECT * FROM inventario_producto WHERE precio > %s"
    productos_caros = Producto.objects.raw(sql, [1000])
    
    return render(request, 'consultas.html', {'productos_caros': productos_caros})
