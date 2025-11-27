# Guía Rápida de Inicio - SIG Backend

## 🚀 Inicio Rápido (Quick Start)

### 1. Preparar Base de Datos PostgreSQL

Abre PostgreSQL y ejecuta:
```sql
CREATE DATABASE SIG;
```

O desde terminal:
```bash
psql -U postgres
CREATE DATABASE SIG;
\q
```

### 2. Configurar Variables de Entorno

Edita el archivo `.env` con tus credenciales:
```env
DB_NAME=SIG
DB_USER=postgres
DB_PASSWORD=TU_PASSWORD_AQUI
DB_HOST=localhost
DB_PORT=5432
```

### 3. Activar Entorno Virtual

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Ejecutar Migraciones

```bash
python manage.py migrate
```

Deberías ver:
```
Running migrations:
  Applying authentication.0001_initial... OK
  Applying buses.0001_initial... OK
  Applying lines.0001_initial... OK
  Applying routes.0001_initial... OK
```

### 5. Crear Superusuario

```bash
python manage.py createsuperuser
```

Ingresa:
- Email: `admin@example.com`
- Nombre: `Admin`
- Apellido: `System`
- Password: `tu_password_seguro`

### 6. Ejecutar Servidor

```bash
python manage.py runserver
```

### 7. Acceder al Admin

Abre el navegador en:
```
http://localhost:8000/admin
```

Login con las credenciales del superusuario.

## 🧪 Datos de Prueba

### Crear Buses de Ejemplo

```python
python manage.py shell
```

```python
from buses.models import Bus

# Bus 104 Roja
Bus.objects.create(
    name="Bus 104 Roja",
    number="104",
    color="Roja",
    company="Transporte El Quior",
    capacity=40,
    description="Ruta El Quior - La Ramada"
)

# Bus 36
Bus.objects.create(
    name="Bus 36",
    number="36",
    color="Azul",
    company="Transporte Ciudad Alegría",
    capacity=35,
    description="Ruta Ciudad de la Alegría - Mutualista"
)

# Verificar
print(f"Buses creados: {Bus.objects.count()}")
```

### Crear Líneas de Ejemplo

```python
from lines.models import Line

# Línea 104
line104 = Line.objects.create(
    name="Línea 104",
    number="104",
    description="Conecta El Quior con La Ramada",
    origin="El Quior",
    destination="La Ramada",
    direction="AMBAS",
    color_code="#FF0000",
    frequency_minutes=15
)

# Asignar buses a la línea
bus104 = Bus.objects.get(number="104")
line104.buses.add(bus104)

# Línea 36
line36 = Line.objects.create(
    name="Línea 36",
    number="36",
    description="Conecta Ciudad de la Alegría con Mutualista",
    origin="Ciudad de la Alegría",
    destination="Mutualista",
    direction="AMBAS",
    color_code="#0000FF",
    frequency_minutes=20
)

bus36 = Bus.objects.get(number="36")
line36.buses.add(bus36)

print(f"Líneas creadas: {Line.objects.count()}")
```

### Crear Usuario de Prueba

```python
from authentication.models import User

user = User.objects.create_user(
    email="usuario@example.com",
    first_name="Juan",
    last_name="Pérez",
    password="password123"
)

print(f"Usuario creado: {user.email}")
print(f"Tiene perfil: {hasattr(user, 'profile')}")
```

## 🔍 Verificar Instalación

### Comando de Verificación Completo

```bash
python manage.py check
```

Debería mostrar: `System check identified no issues (0 silenced).`

### Ver Migraciones Aplicadas

```bash
python manage.py showmigrations
```

Todas deberían tener `[X]`

### Listar Superusuarios

```python
python manage.py shell
```

```python
from authentication.models import User
admins = User.objects.filter(is_superuser=True)
for admin in admins:
    print(f"{admin.email} - {admin.get_full_name()}")
```

## 📊 Panel de Administración

Una vez dentro del admin (`http://localhost:8000/admin`), podrás:

### Authentication
- ✅ Ver/crear/editar usuarios
- ✅ Ver perfiles de usuario
- ✅ Gestionar tokens de recuperación
- ✅ Gestionar tokens de verificación

### Buses
- ✅ Crear nuevos buses
- ✅ Subir imágenes de buses
- ✅ Activar/desactivar buses

### Lines (Líneas)
- ✅ Crear nuevas líneas
- ✅ Asignar buses a líneas
- ✅ Configurar rutas y horarios

### Routes (Rutas)
- ✅ Ver historial de búsquedas
- ✅ Ver rutas guardadas por usuarios

## 🛠️ Comandos Útiles

### Limpiar Base de Datos
```bash
python manage.py flush
```

### Crear Datos de Prueba Automáticamente
```bash
# Crear archivo: authentication/management/commands/create_test_data.py
python manage.py create_test_data
```

### Exportar Datos
```bash
python manage.py dumpdata buses --indent 2 > buses_data.json
python manage.py dumpdata lines --indent 2 > lines_data.json
```

### Importar Datos
```bash
python manage.py loaddata buses_data.json
python manage.py loaddata lines_data.json
```

## ⚠️ Solución de Problemas

### Error: No module named 'decouple'
```bash
pip install python-decouple
```

### Error: connection to server failed
- Verificar que PostgreSQL esté corriendo
- Verificar credenciales en `.env`
- Verificar que la base de datos `SIG` exista

### Error: relation does not exist
```bash
python manage.py migrate --run-syncdb
```

### Error: CSRF verification failed
- Verificar CORS_ALLOWED_ORIGINS en `.env`
- Para desarrollo, DEBUG=True permite más permisos

## 📱 Preparar para Desarrollo de APIs

### Instalar herramientas adicionales (opcional)
```bash
pip install django-extensions ipython
```

Agregar a `INSTALLED_APPS` en `settings.py`:
```python
INSTALLED_APPS = [
    # ...
    'django_extensions',
]
```

### Usar shell_plus
```bash
python manage.py shell_plus
```

Importa automáticamente todos los modelos.

## 🎯 Siguiente Fase

Una vez que todo funcione:

1. **Fase 2: Crear Serializers**
   ```bash
   # Crear serializers.py en cada app
   touch authentication/serializers.py
   touch buses/serializers.py
   touch lines/serializers.py
   touch routes/serializers.py
   ```

2. **Fase 3: Crear Views**
   ```bash
   # Editar views.py en cada app
   ```

3. **Fase 4: Configurar URLs**
   ```bash
   # Crear urls.py en cada app
   touch authentication/urls.py
   touch buses/urls.py
   touch lines/urls.py
   touch routes/urls.py
   ```

4. **Fase 5: Testing**
   ```bash
   python manage.py test
   ```

## 📞 Contacto

Para dudas o problemas, contactar al equipo de backend.

---

**¡Tu backend está listo para desarrollo! 🚀**
