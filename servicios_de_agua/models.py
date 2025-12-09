from django.db import models
from django.utils import timezone

class Cliente(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre del Cliente")
    telefono = models.CharField(max_length=20, verbose_name="Teléfono")
    direccion = models.TextField(verbose_name="Dirección de la obra/casa")
    email = models.EmailField(blank=True, null=True, verbose_name="Email (Opcional)")
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} - {self.direccion}"

class Revision(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, verbose_name="Cliente")
    fecha_programada = models.DateField(default=timezone.now, verbose_name="Fecha de la Revisión")
    descripcion = models.TextField(verbose_name="Trabajo a realizar", help_text="Ej: Revisión caldera, fugas baño principal...")
    completada = models.BooleanField(default=False, verbose_name="¿Trabajo Terminado?")

    class Meta:
        verbose_name = "Revisión / Trabajo"
        verbose_name_plural = "Revisiones y Trabajos"
        ordering = ['fecha_programada'] 

    def __str__(self):
        estado = "✅" if self.completada else "⏳"
        return f"{estado} {self.fecha_programada} - {self.cliente.nombre}"