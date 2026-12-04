from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"

    def __str__(self):
        return self.nombre


class Gorra(models.Model):
    TALLAS = [
        ('UNICA', 'Unitalla / Ajustable'),
        ('S/M', 'S/M (55-57 cm)'),
        ('M/L', 'M/L (58-60 cm)'),
        ('7', '7 (55.8 cm)'),
        ('7 1/8', '7 1/8 (56.8 cm)'),
        ('7 1/4', '7 1/4 (57.7 cm)'),
        ('7 3/8', '7 3/8 (58.7 cm)'),
        ('7 1/2', '7 1/2 (59.6 cm)'),
    ]

    nombre = models.CharField(max_length=150, verbose_name="Modelo de gorra")
    marca = models.CharField(max_length=100, default="New Era")
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name="gorras")
    talla = models.CharField(max_length=15, choices=TALLAS, default='UNICA')
    color = models.CharField(max_length=50)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=1)
    descripcion = models.TextField(blank=True, null=True)
    imagen = models.ImageField(upload_to='gorras/', blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Gorra"
        verbose_name_plural = "Gorras"

    def __str__(self):
        return f"{self.marca} - {self.nombre} ({self.color})"