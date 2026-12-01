
# SmartConnect API

## Proyecto
API RESTful para administrar personas, terrenos, viviendas, puntos de acceso y autorizaciones de acceso.

## Tecnologías
- Python
- Django
- Django REST Framework
- SQLite
- JWT
- Apidog

## Recursos
- Personas
- Terrenos
- Viviendas
- Persona-Vivienda
- Administración de terrenos
- Trabajadores
- Puntos de acceso
- Credenciales
- Intentos de acceso

## Instalación

Crear entorno virtual:

    python -m venv .venv

Activar entorno virtual en Windows:

    .venv\Scripts\Activate.ps1

Instalar dependencias:

    python -m pip install -r requirements.txt

Crear migraciones:

    python manage.py makemigrations

Aplicar migraciones:

    python manage.py migrate

Crear superusuario:

    python manage.py createsuperuser

Ejecutar servidor:

    python manage.py runserver

## Autenticación

Obtener token:

    POST /api/token/

Renovar token:

    POST /api/token/refresh/

## API

Los endpoints están disponibles bajo /api/.

## Proyecto académico

SmartConnect - Programación Back End
INACAP
Unidad 3
