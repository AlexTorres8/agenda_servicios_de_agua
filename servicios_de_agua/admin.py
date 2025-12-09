from django.contrib import admin
from .models import Cliente, Revision

# Esto mejora cómo se ve la lista de clientes
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'telefono', 'direccion')
    search_fields = ('nombre', 'direccion') # Barra de búsqueda

# Esto mejora cómo se ve la lista de revisiones
class RevisionAdmin(admin.ModelAdmin):
    list_display = ('fecha_programada', 'cliente', 'descripcion', 'completada')
    list_filter = ('completada', 'fecha_programada') # Filtros laterales
    date_hierarchy = 'fecha_programada' # Navegación por fechas rápida

admin.site.register(Cliente, ClienteAdmin)
admin.site.register(Revision, RevisionAdmin)

# Personalización del Panel
admin.site.site_header = "Panel de Fontanería"  # Texto en la barra azul (arriba a la izquierda)
admin.site.site_title = "Admin Fontanería"      # Título de la pestaña del navegador
admin.site.index_title = "Gestión del Negocio"  # Título de la página principal