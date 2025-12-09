\# 🔧 Sistema de Gestión y Agenda para Fontaneros



Una aplicación web moderna basada en \*\*Django\*\* para digitalizar la gestión de clientes, programar revisiones y automatizar recordatorios por correo electrónico para profesionales independientes.



!\[Dashboard Preview](inicio.png)



\## 📖 Sobre el Proyecto



Este proyecto nace de la necesidad de simplificar el día a día de un fontanero autónomo. Reemplaza la agenda de papel tradicional por un sistema digital centralizado que permite:



\- Tener una visión clara de la carga de trabajo \*\*mensual y semanal\*\*.

\- Gestionar la \*\*base de datos de clientes\*\* y sus historiales de servicio.

\- Recibir \*\*recordatorios proactivos\*\* de las tareas pendientes para evitar olvidos.

\- El sistema está diseñado con un enfoque \*\*"mobile-first"\*\*, permitiendo su uso cómodo desde un teléfono móvil mientras se está en obra.



\## ✨ Características Principales



\### 📅 Dashboard Interactivo

\- \*\*En PC:\*\* Vista de calendario mensual completo (Cuadrícula) para planificación a largo plazo.

\- \*\*En Móvil:\*\* Vista de "Agenda Vertical" simplificada con controles táctiles compactos para una mejor legibilidad en ruta.



\### 👥 Gestión de Clientes y Trabajos

Panel de administración robusto (\*\*Django Admin\*\*) para dar de alta clientes, asignar direcciones y programar revisiones futuras.



\### 📧 Sistema de Notificaciones por Email

\- \*\*Envío Manual\*\*: Botones en el dashboard para enviarse un resumen de la agenda de la próxima semana o los próximos 30 días al instante.

\- \*\*Envío Automático\*\*: Comando personalizado (\*management command\*) listo para ser programado mediante CRON para enviar resúmenes automáticos cada domingo.



\### 📱 Diseño Responsivo

Interfaz limpia y adaptable construida con \*\*Bootstrap 5\*\*, optimizada para smartphones y tablets.



\### ⚡ Acceso Rápido

Enlaces directos desde las tarjetas del calendario para editar o marcar tareas como completadas.



\## 🛠️ Stack Tecnológico



\- \*\*Backend\*\*: Python 3, Django 5

\- \*\*Frontend\*\*: HTML5, Bootstrap 5, JavaScript, FullCalendar 6

\- \*\*Base de Datos\*\*: SQLite (Desarrollo), fácilmente migrable a PostgreSQL para producción.

\- \*\*Email\*\*: Configuración SMTP (compatible con Gmail y otros proveedores).



\## 🚀 Instalación y Configuración Local



Sigue estos pasos para ejecutar el proyecto en tu máquina local.



\### Requisitos Previos

\- Python 3.10 o superior

\- Git



\### Pasos



1\. \*\*Clonar el repositorio\*\*:

&nbsp;  ```bash

&nbsp;  git clone https://github.com/AlexTorres8/agenda\_servicios\_de\_agua.git

&nbsp;  cd agenda\_servicios\_de\_agua

&nbsp;  ```



2\. \*\*Crear y activar un entorno virtual\*\*:

&nbsp;  ```bash

&nbsp;  python -m venv venv

&nbsp;  # En Windows:

&nbsp;  .\\venv\\Scripts\\activate

&nbsp;  # En macOS/Linux:

&nbsp;  source venv/bin/activate

&nbsp;  ```



3\. \*\*Instalar dependencias\*\*:

&nbsp;  ```bash

&nbsp;  pip install -r requirements.txt

&nbsp;  ```



4\. \*\*Configurar Variables de Entorno (.env)\*\*:

&nbsp;  Crea un archivo llamado `.env` en la raíz del proyecto (junto a `manage.py`) y añade tus credenciales. \*\*No compartas este archivo.\*\*

&nbsp;  

&nbsp;  ```ini

&nbsp;  # .env

&nbsp;  DEBUG=True

&nbsp;  SECRET\_KEY=tu\_clave\_secreta\_larga\_y\_segura

&nbsp;  

&nbsp;  # Configuración de Correo (Ejemplo para Gmail con Contraseña de Aplicación)

&nbsp;  EMAIL\_USER=tu\_correo@gmail.com

&nbsp;  EMAIL\_PASSWORD=tu\_contraseña\_de\_aplicacion\_de\_16\_letras

&nbsp;  ```



5\. \*\*Aplicar migraciones\*\*:

&nbsp;  ```bash

&nbsp;  python manage.py migrate

&nbsp;  ```



6\. \*\*Crear un superusuario\*\* (para acceder al panel):

&nbsp;  ```bash

&nbsp;  python manage.py createsuperuser

&nbsp;  ```



7\. \*\*Iniciar el servidor de desarrollo\*\*:

&nbsp;  ```bash

&nbsp;  python manage.py runserver

&nbsp;  ```



&nbsp;  Visita `http://127.0.0.1:8000` en tu navegador.



\## ⚙️ Automatización (Robot de los Domingos)



El proyecto incluye un comando para enviar automáticamente la agenda de la próxima semana.



\*\*Para probarlo manualmente:\*\*

```bash

python manage.py enviar\_resumen

```



\*\*Configuración en Producción (CRON):\*\*

Para que se ejecute automáticamente todos los domingos (por ejemplo, a las 20:00), añade una entrada al crontab de tu servidor:

```bash

0 20 \* \* 0 /ruta/a/tu/venv/bin/python /ruta/a/tu/proyecto/manage.py enviar\_resumen

```



\## 📸 Capturas de Pantalla Adicionales



\### Vista Móvil

!\[Movil Preview](movil.png)



\### Panel de Administración

!\[Admin Preview](admin.png)



\## 📄 Licencia



Este proyecto está bajo la Licencia MIT - mira el archivo LICENSE para más detalles.



---

Desarrollado con ❤️ por \[AlexTorres8]

