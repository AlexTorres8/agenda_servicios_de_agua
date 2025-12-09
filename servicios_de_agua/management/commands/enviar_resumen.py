from django.core.management.base import BaseCommand
from django.core.mail import send_mail
from django.utils import timezone
from datetime import timedelta
from servicios_de_agua.models import Revision # Importamos tus tablas

class Command(BaseCommand):
    help = 'Envía un correo con las revisiones de la próxima semana'

    def handle(self, *args, **kwargs):
        # 1. Calcular fechas (Desde mañana hasta dentro de 7 días)
        hoy = timezone.now().date()
        inicio_semana = hoy 
        fin_semana = hoy + timedelta(days=7)

        self.stdout.write(f"Buscando revisiones entre {inicio_semana} y {fin_semana}...")

        # 2. Buscar en la base de datos
        revisiones = Revision.objects.filter(
            fecha_programada__range=[inicio_semana, fin_semana],
            completada=False
        )

        # 3. Preparar y enviar el email
        if revisiones.exists():
            mensaje = "Hola, aquí tienes las revisiones para los próximos 7 días:\n\n"
            for rev in revisiones:
                mensaje += f"🔧 {rev.fecha_programada}: {rev.cliente.nombre}\n"
                mensaje += f"   Tarea: {rev.descripcion}\n"
                mensaje += f"   Dirección: {rev.cliente.direccion}\n"
                mensaje += "-----------------------------------\n"
            
            self.stdout.write(self.style.SUCCESS(f'¡Encontradas {revisiones.count()} revisiones! Enviando correo...'))
            
            send_mail(
                '📅 Tu Agenda de Fontanería Semanal', # Asunto
                mensaje, # Cuerpo del mensaje
                'sistema@tuservicio.com', # De quién
                ['alextorresferrandiz@gmail.com'], # A quién (aquí iría el correo del fontanero)
                fail_silently=False,
            )
            
            self.stdout.write(self.style.SUCCESS('✅ Correo enviado correctamente.'))
        else:
            self.stdout.write(self.style.WARNING('No hay revisiones programadas para esta semana.'))