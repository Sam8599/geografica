# Esquema de Base de Datos - SIG Microbuses

## 📊 Diagrama Entidad-Relación (Texto)

```
┌─────────────────────────────────────────────────────────────────────┐
│                          AUTHENTICATION                              │
└─────────────────────────────────────────────────────────────────────┘

┌──────────────────────────┐
│         User             │
├──────────────────────────┤
│ id (PK)                  │
│ username (unique)        │
│ email (unique) ✓         │
│ password                 │
│ first_name               │
│ last_name                │
│ avatar                   │
│ phone                    │
│ address                  │
│ date_of_birth            │
│ identification_number    │
│ is_email_verified        │
│ is_active                │
│ is_staff (admin)         │
│ is_superuser             │
│ created_at               │
│ updated_at               │
└──────────────────────────┘
         │
         │ 1:1
         ▼
┌──────────────────────────┐
│      UserProfile         │
├──────────────────────────┤
│ id (PK)                  │
│ user_id (FK) ✓           │
│ bio                      │
│ location                 │
│ timezone                 │
│ notification_prefs (JSON)│
│ favorite_lines (JSON)    │
│ preferred_language       │
└──────────────────────────┘

         User
         │
         │ 1:N
         ▼
┌──────────────────────────┐
│  PasswordResetToken      │
├──────────────────────────┤
│ id (PK)                  │
│ user_id (FK)             │
│ token (unique)           │
│ created_at               │
│ expires_at               │
│ is_used                  │
│ used_at                  │
└──────────────────────────┘

         User
         │
         │ 1:N
         ▼
┌──────────────────────────┐
│ EmailVerificationToken   │
├──────────────────────────┤
│ id (PK)                  │
│ user_id (FK)             │
│ token (unique)           │
│ created_at               │
│ expires_at               │
│ is_used                  │
│ used_at                  │
└──────────────────────────┘


┌─────────────────────────────────────────────────────────────────────┐
│                          BUSES & LINES                               │
└─────────────────────────────────────────────────────────────────────┘

┌──────────────────────────┐
│          Bus             │
├──────────────────────────┤
│ id (PK)                  │
│ name                     │
│ number                   │
│ color                    │
│ image                    │
│ company                  │
│ capacity                 │
│ description              │
│ is_active                │
│ created_at               │
│ updated_at               │
└──────────────────────────┘
         │
         │ M:N
         ▼
┌──────────────────────────┐
│         Line             │
├──────────────────────────┤
│ id (PK)                  │
│ name                     │
│ number                   │
│ description              │
│ origin                   │
│ destination              │
│ route_geometry_ida (JSON)│
│ route_geometry_vuelta    │
│ direction                │
│ color_code               │
│ stops_ida (JSON)         │
│ stops_vuelta (JSON)      │
│ frequency_minutes        │
│ operating_hours_start    │
│ operating_hours_end      │
│ is_active                │
│ created_at               │
│ updated_at               │
└──────────────────────────┘


┌─────────────────────────────────────────────────────────────────────┐
│                           ROUTES                                     │
└─────────────────────────────────────────────────────────────────────┘

         User                          Line
         │                              │
         │ N:1                          │ M:N
         ▼                              ▼
┌──────────────────────────┐    ┌─────────────┐
│     RouteHistory         │◄───│ ManyToMany  │
├──────────────────────────┤    └─────────────┘
│ id (PK)                  │
│ user_id (FK) ✓           │
│ origin_lat               │
│ origin_lng               │
│ origin_name              │
│ destination_lat          │
│ destination_lng          │
│ destination_name         │
│ route_details (JSON)     │
│ estimated_time_minutes   │
│ estimated_distance_km    │
│ is_favorite              │
│ timestamp                │
└──────────────────────────┘

         User
         │
         │ N:1
         ▼
┌──────────────────────────┐
│      SavedRoute          │
├──────────────────────────┤
│ id (PK)                  │
│ user_id (FK) ✓           │
│ name (unique per user)   │
│ origin_lat               │
│ origin_lng               │
│ origin_name              │
│ destination_lat          │
│ destination_lng          │
│ destination_name         │
│ preferred_route (JSON)   │
│ created_at               │
│ updated_at               │
└──────────────────────────┘
```

## 🗂️ Tablas de la Base de Datos

### Tabla: `users`
| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PK, AUTO | ID único |
| username | VARCHAR(150) | UNIQUE, INDEX | Nombre de usuario (email) |
| email | VARCHAR(254) | UNIQUE, NOT NULL | Email del usuario |
| password | VARCHAR(128) | NOT NULL | Hash de contraseña |
| first_name | VARCHAR(30) | NOT NULL | Nombre |
| last_name | VARCHAR(30) | NOT NULL | Apellido |
| avatar | VARCHAR(100) | NULLABLE | Ruta a imagen |
| phone | VARCHAR(15) | NULLABLE | Teléfono |
| address | TEXT | NULLABLE | Dirección |
| date_of_birth | DATE | NULLABLE | Fecha de nacimiento |
| identification_number | VARCHAR(20) | UNIQUE, NULLABLE | CI |
| is_email_verified | BOOLEAN | DEFAULT FALSE | Email verificado |
| is_active | BOOLEAN | DEFAULT TRUE | Usuario activo |
| is_staff | BOOLEAN | DEFAULT FALSE | Es administrador |
| is_superuser | BOOLEAN | DEFAULT FALSE | Es superusuario |
| created_at | DATETIME | AUTO | Fecha de creación |
| updated_at | DATETIME | AUTO | Última actualización |

### Tabla: `user_profiles`
| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PK, AUTO | ID único |
| user_id | INTEGER | FK(users), UNIQUE | Usuario relacionado |
| bio | TEXT | NULLABLE | Biografía |
| location | VARCHAR(100) | NULLABLE | Ubicación |
| timezone | VARCHAR(50) | DEFAULT 'America/La_Paz' | Zona horaria |
| notification_preferences | JSON | DEFAULT {} | Preferencias notif. |
| favorite_lines | JSON | DEFAULT [] | Líneas favoritas |
| preferred_language | VARCHAR(5) | DEFAULT 'es' | Idioma (es/en) |

### Tabla: `password_reset_tokens`
| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PK, AUTO | ID único |
| user_id | INTEGER | FK(users), INDEX | Usuario |
| token | VARCHAR(255) | UNIQUE, INDEX | Token de reset |
| created_at | DATETIME | AUTO | Fecha de creación |
| expires_at | DATETIME | NOT NULL | Fecha de expiración |
| is_used | BOOLEAN | DEFAULT FALSE | Token usado |
| used_at | DATETIME | NULLABLE | Fecha de uso |

### Tabla: `email_verification_tokens`
| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PK, AUTO | ID único |
| user_id | INTEGER | FK(users), INDEX | Usuario |
| token | VARCHAR(255) | UNIQUE, INDEX | Token de verificación |
| created_at | DATETIME | AUTO | Fecha de creación |
| expires_at | DATETIME | NOT NULL | Fecha de expiración |
| is_used | BOOLEAN | DEFAULT FALSE | Token usado |
| used_at | DATETIME | NULLABLE | Fecha de uso |

### Tabla: `buses`
| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PK, AUTO | ID único |
| name | VARCHAR(100) | NOT NULL | Nombre del bus |
| number | VARCHAR(10) | INDEX | Número de línea |
| color | VARCHAR(50) | NULLABLE | Color del bus |
| image | VARCHAR(100) | NULLABLE | Ruta a imagen |
| company | VARCHAR(100) | NULLABLE | Empresa |
| capacity | INTEGER | NULLABLE, CHECK > 0 | Capacidad |
| description | TEXT | NULLABLE | Descripción |
| is_active | BOOLEAN | DEFAULT TRUE, INDEX | Activo |
| created_at | DATETIME | AUTO | Fecha de creación |
| updated_at | DATETIME | AUTO | Última actualización |

### Tabla: `lines`
| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PK, AUTO | ID único |
| name | VARCHAR(100) | NOT NULL | Nombre línea |
| number | VARCHAR(10) | INDEX | Número |
| description | TEXT | NULLABLE | Descripción |
| origin | VARCHAR(200) | INDEX | Origen |
| destination | VARCHAR(200) | INDEX | Destino |
| route_geometry_ida | JSON | NULLABLE | Coords ruta ida |
| route_geometry_vuelta | JSON | NULLABLE | Coords ruta vuelta |
| direction | VARCHAR(10) | DEFAULT 'AMBAS' | IDA/VUELTA/AMBAS |
| color_code | VARCHAR(7) | DEFAULT '#FF0000' | Color mapa |
| stops_ida | JSON | NULLABLE | Paradas ida |
| stops_vuelta | JSON | NULLABLE | Paradas vuelta |
| frequency_minutes | INTEGER | NULLABLE | Frecuencia |
| operating_hours_start | TIME | NULLABLE | Hora inicio |
| operating_hours_end | TIME | NULLABLE | Hora fin |
| is_active | BOOLEAN | DEFAULT TRUE, INDEX | Activo |
| created_at | DATETIME | AUTO | Fecha de creación |
| updated_at | DATETIME | AUTO | Última actualización |

### Tabla: `lines_buses` (ManyToMany)
| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PK, AUTO | ID único |
| line_id | INTEGER | FK(lines) | Línea |
| bus_id | INTEGER | FK(buses) | Bus |

### Tabla: `route_history`
| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PK, AUTO | ID único |
| user_id | INTEGER | FK(users), INDEX | Usuario |
| origin_lat | FLOAT | NOT NULL | Latitud origen |
| origin_lng | FLOAT | NOT NULL | Longitud origen |
| origin_name | VARCHAR(200) | NULLABLE | Nombre lugar origen |
| destination_lat | FLOAT | NOT NULL | Latitud destino |
| destination_lng | FLOAT | NOT NULL | Longitud destino |
| destination_name | VARCHAR(200) | NULLABLE | Nombre lugar destino |
| route_details | JSON | NULLABLE | Detalles ruta |
| estimated_time_minutes | INTEGER | NULLABLE | Tiempo estimado |
| estimated_distance_km | FLOAT | NULLABLE | Distancia estimada |
| is_favorite | BOOLEAN | DEFAULT FALSE, INDEX | Es favorita |
| timestamp | DATETIME | AUTO, INDEX | Fecha búsqueda |

### Tabla: `route_history_lines` (ManyToMany)
| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PK, AUTO | ID único |
| routehistory_id | INTEGER | FK(route_history) | Historial |
| line_id | INTEGER | FK(lines) | Línea |

### Tabla: `saved_routes`
| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PK, AUTO | ID único |
| user_id | INTEGER | FK(users) | Usuario |
| name | VARCHAR(100) | NOT NULL | Nombre ruta |
| origin_lat | FLOAT | NOT NULL | Latitud origen |
| origin_lng | FLOAT | NOT NULL | Longitud origen |
| origin_name | VARCHAR(200) | NULLABLE | Nombre lugar origen |
| destination_lat | FLOAT | NOT NULL | Latitud destino |
| destination_lng | FLOAT | NOT NULL | Longitud destino |
| destination_name | VARCHAR(200) | NULLABLE | Nombre lugar destino |
| preferred_route | JSON | NULLABLE | Ruta preferida |
| created_at | DATETIME | AUTO | Fecha de creación |
| updated_at | DATETIME | AUTO | Última actualización |

**UNIQUE TOGETHER:** (user_id, name)

## 📈 Índices de Base de Datos

### Índices Automáticos (Django)
- Primary Keys (id) en todas las tablas
- Foreign Keys automáticamente indexadas
- UNIQUE constraints crean índices

### Índices Personalizados
```sql
-- Users
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_username ON users(username);
CREATE INDEX idx_users_is_active ON users(is_active);

-- Buses
CREATE INDEX idx_buses_number ON buses(number);
CREATE INDEX idx_buses_is_active ON buses(is_active);

-- Lines
CREATE INDEX idx_lines_number ON lines(number);
CREATE INDEX idx_lines_origin ON lines(origin);
CREATE INDEX idx_lines_destination ON lines(destination);
CREATE INDEX idx_lines_is_active ON lines(is_active);

-- Route History
CREATE INDEX idx_routehistory_user_timestamp ON route_history(user_id, timestamp DESC);
CREATE INDEX idx_routehistory_is_favorite ON route_history(is_favorite);

-- Tokens
CREATE INDEX idx_password_reset_token ON password_reset_tokens(token);
CREATE INDEX idx_password_reset_user_created ON password_reset_tokens(user_id, created_at DESC);
CREATE INDEX idx_email_verification_token ON email_verification_tokens(token);
CREATE INDEX idx_email_verification_user_created ON email_verification_tokens(user_id, created_at DESC);
```

## 🔗 Relaciones

### One-to-One (1:1)
- `User` → `UserProfile` (CASCADE on delete)

### One-to-Many (1:N)
- `User` → `PasswordResetToken` (CASCADE on delete)
- `User` → `EmailVerificationToken` (CASCADE on delete)
- `User` → `RouteHistory` (CASCADE on delete)
- `User` → `SavedRoute` (CASCADE on delete)

### Many-to-Many (M:N)
- `Line` ↔ `Bus` (through `lines_buses`)
- `RouteHistory` ↔ `Line` (through `route_history_lines`)

## 💾 Tamaño Estimado de Datos

### Usuarios
- Promedio por registro: ~1 KB
- 10,000 usuarios = ~10 MB
- 100,000 usuarios = ~100 MB

### Buses
- Promedio por registro: ~500 bytes (sin imagen)
- Con imagen (100 KB avg): ~100.5 KB
- 100 buses = ~10 MB (con imágenes)

### Lines
- Promedio por registro: ~5 KB (con geometrías JSON)
- 200 líneas = ~1 MB

### Route History
- Promedio por registro: ~2 KB
- 100,000 búsquedas = ~200 MB
- 1,000,000 búsquedas = ~2 GB

## 🔒 Seguridad

### Passwords
- Hasheados con Django PBKDF2
- Salt automático
- No almacenados en texto plano

### Tokens
- Generados con `secrets.token_urlsafe(32)`
- 256 bits de entropía
- URL-safe base64

### Soft Delete
- `is_active = False` en lugar de DELETE
- Preserva integridad referencial
- Permite auditoría

---

**Esquema generado:** Noviembre 27, 2025  
**Django Version:** 4.2.7  
**Base de Datos:** PostgreSQL
