# 🚀 Inicio Rápido - Backend SIG

## ⚡ Comandos para Empezar

### 1. Activar Entorno Virtual
```powershell
cd backend
.\venv\Scripts\activate
```

### 2. Crear Superusuario (si no existe)
```bash
python manage.py createsuperuser
```

Ingresa:
- Username: admin
- Email: admin@ejemplo.com
- Password: (tu contraseña)

### 3. Iniciar Servidor
```bash
python manage.py runserver
```

### 4. Acceder a las URLs

#### Admin de Django
```
http://localhost:8000/admin/
```

#### API Navegable (DRF)
```
http://localhost:8000/api/auth/
http://localhost:8000/api/buses/
http://localhost:8000/api/lines/
http://localhost:8000/api/routes/
```

---

## 📋 Primeros Pasos con la API

### 1. Registrar Usuario
```bash
POST http://localhost:8000/api/auth/register/
Content-Type: application/json

{
    "username": "testuser",
    "email": "test@ejemplo.com",
    "password": "TestPass123!",
    "password_confirm": "TestPass123!",
    "first_name": "Test",
    "last_name": "User"
}
```

### 2. Login
```bash
POST http://localhost:8000/api/auth/login/
Content-Type: application/json

{
    "email": "test@ejemplo.com",
    "password": "TestPass123!"
}
```

Guarda el `access` token que recibes en la respuesta.

### 3. Usar Token en Requests
Agrega este header a todas las peticiones autenticadas:
```
Authorization: Bearer {tu_access_token}
```

---

## 🏗️ Crear Datos de Prueba

### Desde Admin de Django:
1. Ir a `http://localhost:8000/admin/`
2. Login con superusuario
3. Crear:
   - Buses (al menos 5)
   - Líneas (al menos 3)
   - Asignar buses a líneas

### Desde API (con token de admin):

#### Crear Bus
```bash
POST http://localhost:8000/api/buses/
Authorization: Bearer {token}
Content-Type: application/json

{
    "number": "101",
    "name": "Bus Línea 1",
    "color": "Rojo",
    "company": "Trans Bolivia",
    "capacity": 45
}
```

#### Crear Línea
```bash
POST http://localhost:8000/api/lines/
Authorization: Bearer {token}
Content-Type: application/json

{
    "name": "Línea 1 - Plan 3000 - Centro",
    "description": "Ruta desde Plan 3000 hasta el Centro",
    "color_code": "#FF0000",
    "direction": "AMBAS",
    "buses_ids": [1, 2],
    "stops": [
        {
            "name": "Plan 3000",
            "lat": -17.783,
            "lng": -63.182
        },
        {
            "name": "4to Anillo",
            "lat": -17.790,
            "lng": -63.190
        },
        {
            "name": "Plaza 24 de Septiembre",
            "lat": -17.794,
            "lng": -63.200
        }
    ]
}
```

#### Buscar Ruta Óptima
```bash
POST http://localhost:8000/api/routes/optimal/
Authorization: Bearer {token}
Content-Type: application/json

{
    "origin_lat": -17.783,
    "origin_lng": -63.182,
    "destination_lat": -17.794,
    "destination_lng": -63.200,
    "optimize_by": "time"
}
```

---

## 📦 Herramientas Recomendadas para Testing

### Postman
- Importar colección de endpoints
- Guardar tokens automáticamente
- Crear environments

### Thunder Client (VS Code)
- Extensión de VS Code
- Más liviano que Postman
- Integrado en el editor

### HTTPie (Terminal)
```bash
# Instalar
pip install httpie

# Ejemplo de uso
http POST http://localhost:8000/api/auth/login/ email=test@ejemplo.com password=TestPass123!
```

---

## 🐛 Solución de Problemas

### Error de Conexión a Base de Datos
```bash
# Verificar que PostgreSQL esté corriendo
# Verificar credenciales en .env
# Verificar que la base de datos "SIG" exista
```

### Error de Migraciones
```bash
python manage.py migrate
```

### Error de Paquetes
```bash
pip install -r requirements.txt
```

### Ver Logs Detallados
En `settings.py` cambiar:
```python
DEBUG = True
```

---

## 📚 Documentación Completa

Ver `API_DOCUMENTATION.md` para:
- Todos los endpoints disponibles
- Ejemplos de requests/responses
- Códigos de estado HTTP
- Guía de permisos

---

## ✅ Checklist de Verificación

- [ ] Entorno virtual activado
- [ ] Dependencias instaladas
- [ ] Base de datos creada
- [ ] Migraciones aplicadas
- [ ] Superusuario creado
- [ ] Servidor corriendo
- [ ] Acceso al admin funciona
- [ ] API responde correctamente

---

## 🎯 Siguiente: Frontend

Una vez que el backend esté funcionando:
1. Crear proyecto React/Vue
2. Configurar cliente HTTP (Axios)
3. Integrar mapas (Leaflet/Mapbox)
4. Conectar con los endpoints
5. Implementar interfaz de usuario

---

**¡Listo para desarrollar! 🚀**
