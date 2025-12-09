from django.contrib import admin
from django.urls import path
from servicios_de_agua import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.inicio, name='inicio'),
    
    # 👇 NUEVA RUTA: Acepta una palabra clave (tipo) que puede ser 'semana' o 'mes'
    path('enviar-email/<str:periodo>/', views.enviar_reporte, name='enviar_email'),
]