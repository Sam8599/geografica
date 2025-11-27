# API REST - Sistema de Gestión de Rutas de Micros - Santa Cruz

## 📋 Descripción
API RESTful para gestión de rutas de micros en Santa Cruz, Bolivia. Incluye autenticación JWT, gestión de buses, líneas y rutas óptimas.

## 🚀 Instalación y Configuración

### Requisitos Previos
- Python 3.13+
- PostgreSQL 15+
- pip

### Instalación
```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
# Crear archivo .env en la raíz del proyecto
cp .env.example .env

# Ejecutar migraciones
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser

# Iniciar servidor
python manage.py runserver
```

### Variables de Entorno (.env)
```env
# Django
SECRET_KEY=tu_secret_key_aqui
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DB_NAME=SIG
DB_USER=postgres
DB_PASSWORD=tu_password
DB_HOST=localhost
DB_PORT=5432

# JWT
ACCESS_TOKEN_LIFETIME_MINUTES=30
REFRESH_TOKEN_LIFETIME_DAYS=7

# CORS
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

## 📚 Documentación de Endpoints

### Base URL
```
http://localhost:8000/api/
```

---

## 🔐 Autenticación (auth/)

### Registro de Usuario
```http
POST /api/auth/register/
Content-Type: application/json

{
    "username": "usuario123",
    "email": "usuario@ejemplo.com",
    "password": "password123",
    "password_confirm": "password123",
    "first_name": "Juan",
    "last_name": "Pérez"
}
```

**Respuesta (201):**
```json
{
    "message": "Usuario registrado exitosamente",
    "user": {
        "id": 1,
        "username": "usuario123",
        "email": "usuario@ejemplo.com",
        "first_name": "Juan",
        "last_name": "Pérez"
    },
    "tokens": {
        "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
        "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
    }
}
```

### Login
```http
POST /api/auth/login/
Content-Type: application/json

{
    "email": "usuario@ejemplo.com",
    "password": "password123"
}
```

### Logout
```http
POST /api/auth/logout/
Authorization: Bearer {access_token}
Content-Type: application/json

{
    "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Refrescar Token
```http
POST /api/auth/token/refresh/
Content-Type: application/json

{
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Ver Perfil
```http
GET /api/auth/profile/
Authorization: Bearer {access_token}
```

### Actualizar Perfil
```http
PUT /api/auth/profile/
Authorization: Bearer {access_token}
Content-Type: application/json

{
    "first_name": "Juan Carlos",
    "last_name": "Pérez García",
    "phone": "+59177123456"
}
```

### Cambiar Contraseña
```http
POST /api/auth/change-password/
Authorization: Bearer {access_token}
Content-Type: application/json

{
    "old_password": "password123",
    "new_password": "newpassword456",
    "new_password_confirm": "newpassword456"
}
```

---

## 🚌 Buses (buses/)

### Listar Buses
```http
GET /api/buses/
GET /api/buses/?search=linea1
GET /api/buses/?color=rojo
GET /api/buses/?company=Trans%20Bolivia
GET /api/buses/?is_active=true
```

**Respuesta (200):**
```json
{
    "count": 10,
    "next": "http://localhost:8000/api/buses/?page=2",
    "previous": null,
    "results": [
        {
            "id": 1,
            "number": "101",
            "name": "Bus Línea 1",
            "color": "Rojo",
            "is_active": true
        }
    ]
}
```

### Ver Detalle de Bus
```http
GET /api/buses/{id}/
```

**Respuesta (200):**
```json
{
    "id": 1,
    "number": "101",
    "name": "Bus Línea 1",
    "color": "Rojo",
    "image": "http://localhost:8000/media/buses/bus101.jpg",
    "company": "Trans Bolivia",
    "capacity": 45,
    "is_active": true,
    "created_at": "2025-01-15T10:30:00",
    "updated_at": "2025-01-15T10:30:00"
}
```

### Crear Bus (Solo Admin)
```http
POST /api/buses/
Authorization: Bearer {access_token}
Content-Type: multipart/form-data

{
    "number": "102",
    "name": "Bus Línea 2",
    "color": "Azul",
    "company": "Trans Bolivia",
    "capacity": 45,
    "image": [archivo]
}
```

### Actualizar Bus (Solo Admin)
```http
PUT /api/buses/{id}/
PATCH /api/buses/{id}/
Authorization: Bearer {access_token}
```

### Eliminar Bus (Solo Admin - Soft Delete)
```http
DELETE /api/buses/{id}/
Authorization: Bearer {access_token}
```

### Activar/Desactivar Bus (Solo Admin)
```http
POST /api/buses/{id}/activate/
POST /api/buses/{id}/deactivate/
Authorization: Bearer {access_token}
```

### Restaurar Bus Eliminado (Solo Admin)
```http
POST /api/buses/{id}/restore/
Authorization: Bearer {access_token}
```

### Estadísticas de Buses
```http
GET /api/buses/statistics/
```

**Respuesta (200):**
```json
{
    "total_buses": 50,
    "active_buses": 45,
    "inactive_buses": 5,
    "deleted_buses": 2,
    "buses_by_company": {
        "Trans Bolivia": 30,
        "Expreso Santa Cruz": 20
    }
}
```

---

## 🚏 Líneas (lines/)

### Listar Líneas
```http
GET /api/lines/
GET /api/lines/?search=centro
GET /api/lines/?direction=IDA
GET /api/lines/?is_active=true
```

**Respuesta (200):**
```json
{
    "count": 15,
    "next": null,
    "previous": null,
    "results": [
        {
            "id": 1,
            "name": "Línea 1 - Centro",
            "description": "Ruta desde Plan 3000 al Centro",
            "color_code": "#FF0000",
            "direction": "AMBAS",
            "is_active": true,
            "buses_count": 5
        }
    ]
}
```

### Ver Detalle de Línea
```http
GET /api/lines/{id}/
```

**Respuesta (200):**
```json
{
    "id": 1,
    "name": "Línea 1 - Centro",
    "description": "Ruta desde Plan 3000 al Centro",
    "color_code": "#FF0000",
    "direction": "AMBAS",
    "route_geometry_ida": {...},
    "route_geometry_vuelta": {...},
    "stops": [
        {
            "name": "Parada Plan 3000",
            "lat": -17.783,
            "lng": -63.182
        }
    ],
    "buses": [
        {
            "id": 1,
            "number": "101",
            "name": "Bus Línea 1"
        }
    ],
    "is_active": true
}
```

### Crear Línea (Solo Admin)
```http
POST /api/lines/
Authorization: Bearer {access_token}
Content-Type: application/json

{
    "name": "Línea 2 - Equipetrol",
    "description": "Ruta al Equipetrol",
    "color_code": "#0000FF",
    "direction": "AMBAS",
    "buses_ids": [1, 2, 3],
    "stops": [
        {
            "name": "Parada 1",
            "lat": -17.783,
            "lng": -63.182
        }
    ]
}
```

### Buscar Líneas Cercanas
```http
POST /api/lines/search_nearby/
Content-Type: application/json

{
    "lat": -17.783,
    "lng": -63.182,
    "radius_km": 1.0
}
```

**Respuesta (200):**
```json
{
    "count": 3,
    "results": [
        {
            "line": {
                "id": 1,
                "name": "Línea 1 - Centro"
            },
            "distance_km": 0.35,
            "nearest_stop": "Parada Plan 3000"
        }
    ]
}
```

### Información de Buses de una Línea
```http
GET /api/lines/{id}/buses_info/
```

### Asignar Buses a Línea (Solo Admin)
```http
POST /api/lines/{id}/assign_buses/
Authorization: Bearer {access_token}
Content-Type: application/json

{
    "bus_ids": [1, 2, 3]
}
```

### Remover Buses de Línea (Solo Admin)
```http
POST /api/lines/{id}/remove_buses/
Authorization: Bearer {access_token}
Content-Type: application/json

{
    "bus_ids": [1, 2]
}
```

### Estadísticas de Líneas
```http
GET /api/lines/statistics/
```

---

## 🗺️ Rutas (routes/)

### Historial de Rutas del Usuario
```http
GET /api/routes/history/
GET /api/routes/history/?is_favorite=true
Authorization: Bearer {access_token}
```

**Respuesta (200):**
```json
{
    "count": 10,
    "results": [
        {
            "id": 1,
            "origin_lat": -17.783,
            "origin_lng": -63.182,
            "destination_lat": -17.794,
            "destination_lng": -63.200,
            "lines_count": 1,
            "total_distance_km": 3.5,
            "estimated_time_minutes": 15,
            "total_transfers": 0,
            "is_favorite": true,
            "searched_at": "2025-01-15T10:30:00"
        }
    ]
}
```

### Ver Detalle de Ruta en Historial
```http
GET /api/routes/history/{id}/
Authorization: Bearer {access_token}
```

### Marcar/Desmarcar Ruta como Favorita
```http
POST /api/routes/history/{id}/toggle_favorite/
Authorization: Bearer {access_token}
```

### Obtener Solo Favoritos
```http
GET /api/routes/history/favorites/
Authorization: Bearer {access_token}
```

### Estadísticas de Rutas del Usuario
```http
GET /api/routes/history/statistics/
Authorization: Bearer {access_token}
```

---

### Rutas Guardadas
```http
GET /api/routes/saved/
Authorization: Bearer {access_token}
```

### Crear Ruta Guardada
```http
POST /api/routes/saved/
Authorization: Bearer {access_token}
Content-Type: application/json

{
    "name": "Casa - Trabajo",
    "origin_lat": -17.783,
    "origin_lng": -63.182,
    "destination_lat": -17.794,
    "destination_lng": -63.200,
    "preferred_route": {
        "lines": [1, 2],
        "notes": "Tomar Línea 1 en Plan 3000"
    }
}
```

### Encontrar Ruta Óptima (Guarda en Historial)
```http
POST /api/routes/saved/find_optimal/
Authorization: Bearer {access_token}
Content-Type: application/json

{
    "origin_lat": -17.783,
    "origin_lng": -63.182,
    "destination_lat": -17.794,
    "destination_lng": -63.200,
    "optimize_by": "time"
}
```

**Respuesta (200):**
```json
{
    "found": true,
    "lines_used": [
        {
            "id": 1,
            "name": "Línea 1 - Centro",
            "color_code": "#FF0000"
        }
    ],
    "total_distance_km": 3.5,
    "estimated_time_minutes": 15,
    "total_transfers": 0,
    "route_details": {
        "origin_stop": {
            "name": "Parada Plan 3000",
            "lat": -17.783,
            "lng": -63.182
        },
        "destination_stop": {
            "name": "Parada Centro",
            "lat": -17.794,
            "lng": -63.200
        },
        "line_name": "Línea 1 - Centro"
    },
    "history_id": 15
}
```

### Calcular Ruta Óptima (Sin Guardar)
```http
POST /api/routes/optimal/
Authorization: Bearer {access_token}
Content-Type: application/json

{
    "origin_lat": -17.783,
    "origin_lng": -63.182,
    "destination_lat": -17.794,
    "destination_lng": -63.200,
    "optimize_by": "distance"
}
```

---

## 🔒 Permisos

### Niveles de Acceso

1. **Público (sin autenticación)**
   - Ver buses (GET)
   - Ver líneas (GET)
   - Buscar líneas cercanas

2. **Usuario Autenticado**
   - Todo lo público
   - Ver/actualizar perfil
   - Crear/ver historial de rutas
   - Guardar rutas favoritas
   - Calcular rutas óptimas

3. **Admin/Staff**
   - Todo lo de usuario
   - Crear/actualizar/eliminar buses
   - Crear/actualizar/eliminar líneas
   - Asignar buses a líneas
   - Ver usuarios
   - Activar/desactivar usuarios

---

## 📊 Códigos de Estado HTTP

- **200 OK** - Solicitud exitosa
- **201 Created** - Recurso creado exitosamente
- **204 No Content** - Eliminación exitosa
- **400 Bad Request** - Error en los datos enviados
- **401 Unauthorized** - No autenticado
- **403 Forbidden** - Sin permisos
- **404 Not Found** - Recurso no encontrado
- **500 Internal Server Error** - Error del servidor

---

## 🛠️ Tecnologías Utilizadas

- **Django 4.2.7** - Framework web
- **Django REST Framework 3.14.0** - API REST
- **PostgreSQL** - Base de datos
- **Simple JWT** - Autenticación JWT
- **CORS Headers** - Manejo de CORS
- **Pillow** - Procesamiento de imágenes

---

## 📝 Notas

- Todos los endpoints que requieren autenticación deben incluir el header:
  ```
  Authorization: Bearer {access_token}
  ```
- Los tokens de acceso expiran en 30 minutos
- Los tokens de refresco expiran en 7 días
- Las coordenadas deben estar en formato decimal (WGS84)
- Las imágenes de buses se suben como multipart/form-data

---

## 🐛 Reportar Problemas

Para reportar problemas o sugerencias, por favor contactar al equipo de desarrollo.

---

## 👥 Administración

### Panel de Administración Django
```
http://localhost:8000/admin/
```

Usar las credenciales del superusuario creado durante la instalación.
