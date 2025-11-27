# SIG Backend - Sistema de Información Geográfica para Rutas de Microbuses

Backend desarrollado en Django + PostgreSQL para la aplicación móvil de rutas de microbuses en Santa Cruz de la Sierra, Bolivia.

## 📋 Descripción del Proyecto

Sistema backend que proporciona APIs REST para:
- Gestión de usuarios (registro, login, perfil)
- Gestión de microbuses y líneas de transporte
- Búsqueda de rutas óptimas
- Historial de búsquedas para usuarios registrados

## 🏗️ Arquitectura

### Módulos Principales

#### 1. **Authentication** (Autenticación de Usuarios)
- **Modelos:**
  - `User`: Usuario personalizado con email como identificador
  - `UserProfile`: Perfil extendido con preferencias
  - `PasswordResetToken`: Tokens para recuperación de contraseña
  - `EmailVerificationToken`: Tokens para verificación de email

- **Características:**
  - Autenticación basada en JWT (JSON Web Tokens)
  - Sistema de registro y login con email
  - Recuperación de contraseña por email
  - Verificación de email
  - Soft delete de usuarios (desactivación)
  - Dos tipos de usuario: Regular y Administrador

#### 2. **Buses** (Gestión de Microbuses)
- **Modelo:** `Bus`
  - Número y nombre del bus
  - Color y empresa de transporte
  - Capacidad de pasajeros
  - Imagen del bus
  - Soft delete

- **Permisos:** Solo administradores pueden crear/editar/eliminar

#### 3. **Lines** (Gestión de Líneas de Transporte)
- **Modelo:** `Line`
  - Número y nombre de la línea
  - Origen y destino
  - Geometría de ruta (ida y vuelta) almacenada en JSON
  - Paradas con coordenadas
  - Color para visualización en mapa
  - Horarios y frecuencia de servicio
  - Relación con buses

- **Permisos:** Solo administradores pueden crear/editar/eliminar

#### 4. **Routes** (Historial de Rutas)
- **Modelos:**
  - `RouteHistory`: Historial de búsquedas de rutas
  - `SavedRoute`: Rutas guardadas por el usuario

- **Características:**
  - Solo usuarios autenticados pueden guardar historial
  - Almacena origen, destino y líneas utilizadas
  - Métricas de tiempo y distancia
  - Rutas favoritas
  - Usuarios anónimos no guardan historial

## 🛠️ Tecnologías Utilizadas

- **Django 4.2.7** - Framework web
- **Django REST Framework 3.14.0** - APIs REST
- **PostgreSQL** - Base de datos
- **Simple JWT** - Autenticación con tokens JWT
- **django-cors-headers** - CORS para permitir peticiones desde frontend
- **Pillow** - Manejo de imágenes
- **python-decouple** - Variables de entorno

## 📦 Instalación y Configuración

### Prerrequisitos

- Python 3.13+
- PostgreSQL 12+
- pip

### Pasos de Instalación

1. **Clonar el repositorio**
```bash
cd backend
```

2. **Crear entorno virtual**
```bash
python -m venv venv
```

3. **Activar entorno virtual**
```bash
# Windows
.\\venv\\Scripts\\Activate.ps1

# Linux/Mac
source venv/bin/activate
```

4. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

5. **Configurar variables de entorno**

Copiar `.env.example` a `.env` y configurar:

```env
# Django Settings
DJANGO_SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database Settings
DB_NAME=SIG
DB_USER=postgres
DB_PASSWORD=your-password-here
DB_HOST=localhost
DB_PORT=5432

# JWT Settings
ACCESS_TOKEN_LIFETIME_MINUTES=30
REFRESH_TOKEN_LIFETIME_DAYS=7

# CORS Settings
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

6. **Crear base de datos PostgreSQL**
```sql
CREATE DATABASE SIG;
```

7. **Ejecutar migraciones**
```bash
python manage.py migrate
```

8. **Crear superusuario**
```bash
python manage.py createsuperuser
```

9. **Ejecutar servidor de desarrollo**
```bash
python manage.py runserver
```

El servidor estará disponible en: `http://localhost:8000`

## 🔑 Estructura de Usuarios

### Usuario Regular
- Puede registrarse y hacer login
- Puede ver buses y líneas
- Puede buscar rutas
- Puede guardar historial de búsquedas (si está autenticado)
- Puede editar su perfil
- Puede eliminar su cuenta (soft delete)

### Administrador (Superusuario)
- Acceso al panel de administración Django
- Puede gestionar todos los usuarios
- Puede crear/editar/eliminar buses
- Puede crear/editar/eliminar líneas
- Puede ver historial de todos los usuarios
- No puede editar datos de otros usuarios (solo ver/eliminar)

## 📊 Modelos de Datos

### User (Usuario)
```python
- email (EmailField, unique)
- first_name (CharField)
- last_name (CharField)
- avatar (ImageField)
- phone (CharField)
- address (TextField)
- date_of_birth (DateField)
- identification_number (CharField, unique)
- is_email_verified (BooleanField)
- is_active (BooleanField)
- is_staff (BooleanField) # Administrador
- created_at (DateTimeField)
- updated_at (DateTimeField)
```

### Bus
```python
- name (CharField) # "Bus 104 Roja"
- number (CharField) # "104"
- color (CharField) # "Roja"
- image (ImageField)
- company (CharField)
- capacity (IntegerField)
- description (TextField)
- is_active (BooleanField)
```

### Line (Línea)
```python
- name (CharField) # "Línea 104"
- number (CharField) # "104"
- description (TextField)
- origin (CharField) # "El Quior"
- destination (CharField) # "La Ramada"
- route_geometry_ida (JSONField) # Coordenadas ruta ida
- route_geometry_vuelta (JSONField) # Coordenadas ruta vuelta
- direction (CharField) # IDA/VUELTA/AMBAS
- color_code (CharField) # #FF0000
- buses (ManyToManyField)
- stops_ida (JSONField)
- stops_vuelta (JSONField)
- frequency_minutes (IntegerField)
- operating_hours_start (TimeField)
- operating_hours_end (TimeField)
- is_active (BooleanField)
```

### RouteHistory (Historial de Rutas)
```python
- user (ForeignKey)
- origin_lat (FloatField)
- origin_lng (FloatField)
- origin_name (CharField)
- destination_lat (FloatField)
- destination_lng (FloatField)
- destination_name (CharField)
- lines_used (ManyToManyField)
- route_details (JSONField)
- estimated_time_minutes (IntegerField)
- estimated_distance_km (FloatField)
- is_favorite (BooleanField)
- timestamp (DateTimeField)
```

## 🔐 Autenticación

El sistema utiliza **JWT (JSON Web Tokens)** para autenticación:

### Obtener tokens
```http
POST /api/auth/login/
Content-Type: application/json

{
  "email": "usuario@example.com",
  "password": "contraseña"
}

Response:
{
  "access": "eyJ0eXAiOiJKV1QiLC...",
  "refresh": "eyJ0eXAiOiJKV1QiLC...",
  "user": {...}
}
```

### Usar token en peticiones
```http
GET /api/buses/
Authorization: Bearer eyJ0eXAiOiJKV1QiLC...
```

### Refrescar token
```http
POST /api/auth/token/refresh/
Content-Type: application/json

{
  "refresh": "eyJ0eXAiOiJKV1QiLC..."
}
```

## 🌐 Endpoints Principales

### Autenticación
- `POST /api/auth/register/` - Registro de usuario
- `POST /api/auth/login/` - Login
- `POST /api/auth/logout/` - Logout
- `GET /api/auth/me/` - Obtener usuario actual
- `PUT /api/auth/profile/` - Actualizar perfil
- `POST /api/auth/change-password/` - Cambiar contraseña
- `POST /api/auth/password-reset/` - Solicitar reset de contraseña
- `POST /api/auth/password-reset-confirm/` - Confirmar reset

### Buses (Admin only para CUD, público para R)
- `GET /api/buses/` - Listar buses
- `POST /api/buses/` - Crear bus (admin)
- `GET /api/buses/{id}/` - Detalle de bus
- `PUT /api/buses/{id}/` - Actualizar bus (admin)
- `DELETE /api/buses/{id}/` - Eliminar bus (admin)

### Líneas (Admin only para CUD, público para R)
- `GET /api/lines/` - Listar líneas
- `POST /api/lines/` - Crear línea (admin)
- `GET /api/lines/{id}/` - Detalle de línea
- `PUT /api/lines/{id}/` - Actualizar línea (admin)
- `DELETE /api/lines/{id}/` - Eliminar línea (admin)
- `GET /api/lines/search/` - Buscar líneas por ubicación

### Rutas (Solo usuarios autenticados)
- `GET /api/routes/history/` - Historial de búsquedas
- `POST /api/routes/history/` - Guardar búsqueda
- `POST /api/routes/find-optimal/` - Encontrar ruta óptima (Dijkstra)
- `GET /api/routes/saved/` - Rutas guardadas
- `POST /api/routes/saved/` - Guardar ruta frecuente

### Admin (Solo superusuarios)
- `GET /api/admin/users/` - Listar todos los usuarios
- `GET /api/admin/users/{id}/` - Ver detalles de usuario
- `DELETE /api/admin/users/{id}/` - Desactivar usuario
- `GET /api/admin/users/{id}/history/` - Ver historial de usuario

## 📁 Estructura del Proyecto

```
backend/
├── authentication/          # App de autenticación
│   ├── models.py           # User, UserProfile, Tokens
│   ├── serializers.py      # (Por crear)
│   ├── views.py            # (Por crear)
│   ├── urls.py             # (Por crear)
│   ├── admin.py            # Configuración admin
│   └── signals.py          # Señales para crear perfil
├── buses/                  # App de gestión de buses
│   ├── models.py           # Bus
│   ├── serializers.py      # (Por crear)
│   ├── views.py            # (Por crear)
│   ├── urls.py             # (Por crear)
│   └── admin.py            # Configuración admin
├── lines/                  # App de gestión de líneas
│   ├── models.py           # Line
│   ├── serializers.py      # (Por crear)
│   ├── views.py            # (Por crear)
│   ├── urls.py             # (Por crear)
│   └── admin.py            # Configuración admin
├── routes/                 # App de rutas e historial
│   ├── models.py           # RouteHistory, SavedRoute
│   ├── serializers.py      # (Por crear)
│   ├── views.py            # (Por crear)
│   ├── urls.py             # (Por crear)
│   └── admin.py            # Configuración admin
├── sig_backend/            # Configuración del proyecto
│   ├── settings.py         # Configuración Django
│   ├── urls.py             # URLs principales
│   └── wsgi.py             # WSGI
├── manage.py               # CLI de Django
├── requirements.txt        # Dependencias
├── .env                    # Variables de entorno
├── .env.example            # Ejemplo de variables
└── README.md               # Este archivo
```

## 🚀 Próximos Pasos

### Fase 1: APIs REST (Siguiente)
- [ ] Crear serializers para todos los modelos
- [ ] Crear views y viewsets con DRF
- [ ] Configurar URLs de cada app
- [ ] Implementar permisos personalizados
- [ ] Crear endpoints de administración

### Fase 2: Funcionalidades Avanzadas
- [ ] Implementar algoritmo Dijkstra para rutas óptimas
- [ ] Sistema de búsqueda de líneas por ubicación (radio)
- [ ] Filtros avanzados para búsquedas
- [ ] Paginación y optimización de queries

### Fase 3: Mejoras
- [ ] Migrar geometrías a PostGIS (LineString)
- [ ] Sistema de caché con Redis
- [ ] Tests unitarios y de integración
- [ ] Documentación automática con Swagger/OpenAPI
- [ ] Deploy en producción

## 📝 Notas Importantes

### Usuarios Anónimos vs Registrados

- **Usuarios Anónimos:**
  - Pueden ver buses y líneas
  - Pueden buscar rutas
  - NO guardan historial (se pierde al cerrar app)
  
- **Usuarios Registrados:**
  - Todas las funciones de anónimos
  - Historial persistente de búsquedas
  - Rutas favoritas y guardadas
  - Preferencias personalizadas

### Soft Delete

El sistema implementa "soft delete" para usuarios:
- Al eliminar usuario, se marca `is_active = False`
- Los datos se conservan en la base de datos
- El usuario no puede iniciar sesión
- Puede contactar soporte para reactivación

### PostGIS (Futuro)

Actualmente las geometrías de rutas se almacenan como JSON. En producción se recomienda:
1. Instalar PostGIS
2. Usar `django.contrib.gis`
3. Cambiar `JSONField` a `LineStringField`
4. Habilitar consultas espaciales

## 👥 Equipo de Desarrollo

- **Backend Team** - Desarrollo de APIs y base de datos
- **Frontend Mobile Team** - Aplicación Flutter
- **Frontend Web Team** - Panel de administración web

## 📄 Licencia

Este proyecto es parte de un trabajo académico para el curso de SIG.

## 🐛 Reportar Problemas

Para reportar bugs o solicitar features, contactar al equipo de desarrollo.

---

**Versión:** 1.0.0  
**Última actualización:** Noviembre 2025
