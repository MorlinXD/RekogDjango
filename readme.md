# Clasificador de Imágenes - Examen Práctico

## Descripción
Aplicación Django integrada con AWS Lambda para clasificar imágenes automáticamente.

## Arquitectura
- **Backend:** Django + Django REST Framework
- **Clasificación IA:** AWS Lambda (Python 3.11)
- **Frontend:** HTML + Bootstrap 5
- **Base de datos:** SQLite (desarrollo)

## Instalación local
```bash
pip install django djangorestframework boto3 pillow
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Endpoints API
| Método | URL                 | Descripción     |
|--------|---------------------|-----------------|
| GET    | /api/imagenes/      | Listar imágenes |
| POST   | /api/imagenes/      | Crear imagen    |
| GET    | /api/imagenes/{id}/ | Ver imagen      |
| PUT    | /api/imagenes/{id}/ | Actualizar      |
| DELETE | /api/imagenes/{id}/ | Eliminar        |

## Función Lambda
- Recibe imagen en base64 o por nombre de archivo
- Clasifica en: Factura, Documento, Foto, Documento Escaneado
- Llama al backend Django para guardar el resultado

## Uso
1. Abrir http://127.0.0.1:8000/
2. Seleccionar una imagen
3. Clic en "Clasificar y Guardar"
4. Ver resultado en la interfaz o en /api/imagenes/