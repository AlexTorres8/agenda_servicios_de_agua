<div align="center">

# 🔧 Sistema de Gestión y Agenda para Fontaneros

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.0-092E20?style=for-the-badge&logo=django&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-563D7C?style=for-the-badge&logo=bootstrap&logoColor=white)
![FullCalendar](https://img.shields.io/badge/FullCalendar-6-4285F4?style=for-the-badge&logo=google-calendar&logoColor=white)

<p>
Una aplicación web moderna para digitalizar la gestión de clientes, programar revisiones y automatizar recordatorios por correo electrónico.
<br>
<strong>Diseñada con enfoque "Mobile-First" para profesionales en movimiento.</strong>
</p>

![Dashboard Preview](<img width="1917" height="813" alt="Captura de pantalla 2025-12-09 100901" src="https://github.com/user-attachments/assets/8a2f145e-2568-4c02-9bc9-943f1bb61573" />)

</div>

---

## 📖 Sobre el Proyecto

Este proyecto nace de la necesidad de simplificar el día a día de un fontanero autónomo. Reemplaza la agenda de papel tradicional por un sistema digital centralizado que permite:

* ✅ Tener una visión clara de la carga de trabajo **mensual y semanal**.
* ✅ Gestionar la **base de datos de clientes** y sus historiales de servicio.
* ✅ Recibir **recordatorios proactivos** de las tareas pendientes para evitar olvidos.
* ✅ Consultar todo desde el móvil mientras se está en la obra.

---

## ✨ Características Principales

### 📅 Dashboard Híbrido e Inteligente
* **En PC:** Vista de calendario mensual completo (Cuadrícula) para planificación a largo plazo.
* **En Móvil:** Vista de "Agenda Vertical" simplificada con controles táctiles compactos para una mejor legibilidad en ruta.

### 👥 Gestión de Clientes y Trabajos
Panel de administración robusto (**Django Admin**) para dar de alta clientes, asignar direcciones, teléfonos y programar revisiones futuras.

### 📧 Sistema de Notificaciones
* **Envío Manual:** Botones rápidos en el dashboard para enviarte la agenda de la próxima semana o mes al instante.
* **Envío Automático:** Script personalizado listo para integrarse con CRON y recibir un resumen cada domingo por la noche.

### ⚡ Acceso Rápido
Enlaces directos desde las tarjetas del calendario para editar tareas, ver la dirección o marcar trabajos como completados con un solo clic.

---

## 🛠️ Stack Tecnológico

| Componente | Tecnología |
| :--- | :--- |
| **Backend** | Python 3, Django 5 |
| **Frontend** | HTML5, Bootstrap 5, JavaScript |
| **Librería Calendario** | FullCalendar 6 |
| **Base de Datos** | SQLite (Dev) / PostgreSQL (Prod) |
| **Email** | SMTP (Gmail/SendGrid) |

---

## 🚀 Instalación y Configuración Local

Sigue estos pasos para ejecutar el proyecto en tu ordenador.

### 1. Clonar el repositorio
```bash
git clone [https://github.com/AlexTorres8/agenda_servicios_de_agua.git](https://github.com/AlexTorres8/agenda_servicios_de_agua.git)
cd agenda_servicios_de_agua

### 2. Crear y activar un entorno virtual
```bash
python -m venv venv

# En Windows:
.\\venv\\Scripts\\activate

# En macOS/Linux:
sudo source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar Variables de Entorno (.env)
Crea un archivo llamado `.env` en la raíz del proyecto (junto a `manage.py`) y añade tus credenciales. **No compartas este archivo**.

```ini
# .env
DEBUG=True
SECRET_KEY=tu_clave_secreta_larga_y_segura

# Configuración de Correo (Ejemplo para Gmail con Contraseña de Aplicación)
EMAIL_USER=tu_correo@gmail.com
EMAIL_PASSWORD=tu_contraseña_de_aplicacion_de_16_letras
```

### 5. Aplicar migraciones
```bash
python manage.py migrate
```

### 6. Crear un superusuario (para acceder al panel)
```bash
python manage.py createsuperuser
```

### 7. Iniciar el servidor de desarrollo
```bash
python manage.py runserver
```

&nnbsp; Visita `http://127.0.0.1:8000` en tu navegador.

---

## ⚙️ Automatización (Robot de los Domingos)

El proyecto incluye un comando para enviar automáticamente la agenda de la próxima semana.

### Para probarlo manualmente:
```bash
python manage.py enviar_resumen
```

### Configuración en Producción (CRON):
Para que se ejecute automáticamente todos los domingos (por ejemplo, a las 20:00), añade una entrada al crontab de tu servidor:
```bash
0 20 * * 0 /ruta/a/tu/venv/bin/python /ruta/a/tu/proyecto/manage.py enviar_resumen
```

---

## 📸 Capturas de Pantalla Adicionales

### Vista Móvil
![Movil Preview](<img width="426" height="905" alt="Captura de pantalla 2025-12-09 101019" src="https://github.com/user-attachments/assets/2f3827b3-2528-4b69-8881-0bed67c5ad21" />)

### Panel de Administración
![Admin Preview](<img width="429" height="906" alt="Captura de pantalla 2025-12-09 101218" src="https://github.com/user-attachments/assets/b97d18e0-ddec-48bd-b19a-f67e42776881" />)

---

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - mira el archivo LICENSE para más detalles.

---

Desarrollado con ❤️ por [AlexTorres8]
    
