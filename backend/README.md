# FitLife Backend 🏋️

Backend API para la aplicación FitLife - Tu asistente personal de fitness y nutrición.

## 🚀 Tecnologías

- **FastAPI** - Framework web moderno y rápido
- **PostgreSQL** - Base de datos relacional
- **SQLAlchemy** - ORM async
- **Pydantic** - Validación de datos
- **JWT** - Autenticación
- **OpenAI** - Asistente IA Premium ⭐

## 📋 Requisitos

- Python 3.11+
- PostgreSQL 14+
- pip

## ⚙️ Configuración

### 1. Crear entorno virtual

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Instalar dependencias

```powershell
pip install -r requirements.txt
```

### 3. Configurar variables de entorno

Copia `.env.example` a `.env` y configura las variables:

```powershell
cp .env.example .env
```

Edita `.env` con tus configuraciones:

```env
DATABASE_URL=postgresql+asyncpg://tu_usuario:tu_password@localhost:5432/fitness_app
SECRET_KEY=tu-clave-secreta-super-segura
OPENAI_API_KEY=tu-api-key-de-openai
```

### 4. Crear base de datos

```powershell
# En PostgreSQL
createdb fitness_app
```

### 5. Ejecutar migraciones (próximamente con Alembic)

Por ahora las tablas se crean automáticamente en modo desarrollo.

## 🏃 Ejecutar el servidor

```powershell
# Modo desarrollo
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# O usando Python
python -m uvicorn app.main:app --reload
```

La API estará disponible en: `http://localhost:8000`

## 📚 Documentación

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🗂️ Estructura del Proyecto

```
backend/
├── app/
│   ├── api/
│   │   └── v1/
│   │       ├── endpoints/      # Endpoints de la API
│   │       └── router.py       # Router principal
│   ├── core/
│   │   ├── config.py          # Configuración
│   │   └── security.py        # Autenticación
│   ├── db/
│   │   ├── base.py           # Base de modelos
│   │   └── session.py        # Sesión de BD
│   ├── models/               # Modelos SQLAlchemy
│   ├── schemas/              # Schemas Pydantic
│   └── main.py              # Aplicación principal
├── requirements.txt
└── .env
```

## 🔑 Endpoints Principales

### Autenticación
- `POST /api/v1/auth/register` - Registrar usuario
- `POST /api/v1/auth/login` - Iniciar sesión
- `POST /api/v1/auth/refresh` - Refrescar token

### Usuarios
- `GET /api/v1/users/me` - Obtener perfil
- `PUT /api/v1/users/me` - Actualizar perfil

### Ejercicios
- `GET /api/v1/exercises` - Listar ejercicios
- `GET /api/v1/exercises/{id}` - Detalle de ejercicio

### Rutinas
- `POST /api/v1/routines` - Crear rutina
- `GET /api/v1/routines` - Mis rutinas
- `POST /api/v1/routines/workouts` - Registrar entrenamiento

### Nutrición
- `POST /api/v1/nutrition/meals` - Registrar comida
- `GET /api/v1/nutrition/meals/daily/{date}` - Resumen diario

### Dashboard
- `GET /api/v1/dashboard/stats` - Estadísticas

### Asistente IA Premium ⭐
- `POST /api/v1/ai/generate-routine` - Generar rutina con IA
- `POST /api/v1/ai/chat` - Chat con asistente fitness
- `POST /api/v1/ai/suggest-meals` - Sugerencias de comidas

**Nota**: Requiere `is_premium = true` en la tabla users. Ver [AI_README.md](./AI_README.md) para más detalles.

## 🧪 Testing (próximamente)

```powershell
pytest
```

## 📝 Notas de Desarrollo

- Las tablas se crean automáticamente en modo DEBUG
- Los errores de importación son normales hasta instalar las dependencias
- **Sistema de IA**: Totalmente funcional. Ver [AI_README.md](./AI_README.md) para configuración
- Para habilitar premium: Ejecuta `enable_premium.sql` o actualiza manualmente la DB

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

MIT

---

Desarrollado con ❤️ para FitLife
