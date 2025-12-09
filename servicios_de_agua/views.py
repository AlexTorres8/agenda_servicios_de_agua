from django.shortcuts import render, redirect # <--- AÑADIDO redirect
from django.utils import timezone
from django.core.mail import send_mail        # <--- AÑADIDO para enviar correos
from django.contrib import messages           # <--- AÑADIDO para las alertas
from datetime import timedelta
from .models import Revision
import json

def inicio(request):
    revisiones = Revision.objects.filter(completada=False)
    eventos = []
    hoy = timezone.now().date()

    for rev in revisiones:
        color = '#dc3545' if rev.fecha_programada < hoy else '#0d6efd'
        eventos.append({
            'title': f"{rev.cliente.nombre} ({rev.descripcion})",
            'start': rev.fecha_programada.strftime("%Y-%m-%d"),
            'url': f"/admin/servicios_de_agua/revision/{rev.id}/change/",
            'backgroundColor': color,
            'borderColor': color
        })
    
    eventos_json = json.dumps(eventos)
    return render(request, 'inicio.html', {'eventos_json': eventos_json})

# 👇 ESTA ES LA FUNCIÓN NUEVA PARA LOS BOTONES
def enviar_reporte(request, periodo):
    hoy = timezone.now().date()
    
    # Decidimos cuántos días mirar
    if periodo == 'semana':
        dias = 7
        titulo_email = "Agenda Semanal"
    elif periodo == 'mes':
        dias = 30
        titulo_email = "Agenda Mensual (30 días)"
    else:
        dias = 7 # Por defecto
        titulo_email = "Agenda"

    limite = hoy + timedelta(days=dias)

    # Buscamos las revisiones
    revisiones = Revision.objects.filter(
        fecha_programada__range=[hoy, limite],
        completada=False
    )

    if revisiones.exists():
        mensaje = f"Hola, aquí tienes tu {titulo_email}:\n\n"
        for rev in revisiones:
            mensaje += f"🔧 {rev.fecha_programada}: {rev.cliente.nombre}\n"
            mensaje += f"   Tarea: {rev.descripcion}\n"
            mensaje += f"   Dirección: {rev.cliente.direccion}\n"
            mensaje += "-----------------------------------\n"
        
        # Enviamos el email (Usa la configuración de settings.py)
        send_mail(
            f'📅 {titulo_email}',
            mensaje,
            'sistema@tuservicio.com',
            ['alextorresferrandiz@gmail.com'], 
            fail_silently=False,
        )
        # Mensaje de éxito verde
        messages.success(request, f"✅ Correo de {periodo} enviado correctamente.")
    else:
        # Mensaje de aviso amarillo
        messages.warning(request, f"⚠️ No hay tareas para este {periodo}, no se envió correo.")

    # Volvemos al calendario
    return redirect('inicio')