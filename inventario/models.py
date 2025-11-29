from django.db import models

# 1. Modelo Independiente (Categoría)
class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

# 2. Modelo para relación Muchos a Muchos (Etiqueta)
class Etiqueta(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

# 3. Modelo Principal (Producto)
class Producto(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Relación Muchos a Uno (Un producto tiene una categoría)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='productos')
    
    # Relación Muchos a Muchos (Un producto tiene muchas etiquetas)
    etiquetas = models.ManyToManyField(Etiqueta, blank=True)

    def __str__(self):
        return self.nombre

# 4. Modelo Uno a Uno (Detalles técnicos)
class DetalleProducto(models.Model):
    producto = models.OneToOneField(Producto, on_delete=models.CASCADE, related_name='detalle')
    dimensiones = models.CharField(max_length=100, help_text="Ej: 20x30x10 cm")
    peso = models.DecimalField(max_digits=5, decimal_places=2, help_text="En Kg")
    fecha_fabricacion = models.DateField()

    def __str__(self):
        return f"Detalles de {self.producto.nombre}"