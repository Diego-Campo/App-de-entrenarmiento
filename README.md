# 🏋️ Fitness App - Tu Asistente Personal de Entrenamiento

Una aplicación móvil completa para seguimiento de fitness que incluye rutinas de ejercicio, nutrición, mediciones corporales y un asistente inteligente con IA.

## 📖 ¿Qué es esta aplicación?
hola
Esta es una aplicación para **hacer seguimiento de tu entrenamiento y nutrición**. Te permite:

- 📝 Crear rutinas de ejercicio personalizadas
- 💪 Registrar tus entrenamientos con series, repeticiones y peso
- 🍎 Llevar control de lo que comes (calorías, proteínas, etc.)
- 📊 Ver gráficas de tu progreso
- 📏 Registrar medidas corporales (peso, grasa, músculo)
- 🤖 **PREMIUM**: Generar rutinas automáticas con Inteligencia Artificial
- 💬 **PREMIUM**: Chatear con un asistente fitness que responde tus dudas
- 🍽️ **PREMIUM**: Obtener planes de comidas personalizados

## 🎯 ¿Cómo funciona?

La aplicación tiene **2 partes principales**:

### 1. **Backend** (El cerebro - servidor)
- Escrito en **Python** (lenguaje de programación)
- Guarda todos los datos en una base de datos **PostgreSQL**
- Se comunica con **OpenAI** para las funciones de IA
- Corre en tu computadora en http://localhost:8000

### 2. **Frontend** (La cara - aplicación móvil)
- Escrito en **Flutter** (framework para apps móviles)
- Es lo que ves y tocas en tu teléfono
- Se conecta al backend para guardar/obtener datos

```
┌─────────────────┐
│   TU TELÉFONO   │  ← Lo que ves
│   (Flutter)     │
└────────┬────────┘
         │ Internet
         ↓
┌─────────────────┐
│   SERVIDOR      │  ← Procesa todo
│   (Python)      │
└────────┬────────┘
         │
         ↓
┌─────────────────┐
│  BASE DE DATOS  │  ← Guarda todo
│  (PostgreSQL)   │
└─────────────────┘
```

## 🚀 Instalación Paso a Paso

### Requisitos Previos

Necesitas instalar estos programas primero:

1. **Python 3.11 o superior**
   - Descarga de: https://www.python.org/downloads/
   - En la instalación, marca "Add Python to PATH"

2. **PostgreSQL 14 o superior**
   - Descarga de: https://www.postgresql.org/download/
   - Durante instalación, recuerda tu contraseña (la necesitarás)

3. **Flutter 3.38 o superior**
   - Descarga de: https://flutter.dev/docs/get-started/install
   - Sigue la guía de instalación para Windows

4. **Git**
   - Descarga de: https://git-scm.com/download/win

### Paso 1: Descargar el proyecto

```powershell
# Abre PowerShell y navega a donde quieres guardar el proyecto
cd C:\Users\TuUsuario\Documentos

# Clona el repositorio
git clone https://github.com/tu-usuario/fitness-app.git
cd fitness-app
```

### Paso 2: Configurar el Backend (Servidor)

```powershell
# Ve a la carpeta del backend
cd backend

# Crea un entorno virtual de Python (un espacio aislado)
python -m venv venv

# Activa el entorno virtual
.\venv\Scripts\Activate.ps1

# Instala todas las dependencias (librerías necesarias)
pip install -r requirements.txt
```

**Configurar variables de entorno:**

1. Copia el archivo `.env.example` y renómbralo a `.env`
2. Abre `.env` con Notepad y edita:

```env
# Tu contraseña de PostgreSQL
DATABASE_URL=postgresql+asyncpg://postgres:TU_CONTRASEÑA@localhost:5432/fitness_app

# Una clave secreta (puede ser cualquier texto largo)
SECRET_KEY=cambia-esto-por-algo-super-secreto-y-largo-123456789

# Tu API Key de OpenAI (solo si quieres usar IA)
OPENAI_API_KEY=sk-tu-api-key-aqui
```

**Crear la base de datos:**

```powershell
# Abre una nueva terminal de PostgreSQL (psql)
# Usuario: postgres, Contraseña: la que pusiste al instalar

createdb fitness_app
```

**Poblar con datos iniciales:**

```powershell
# Agregar ejercicios
python seed_exercises.py

# Agregar alimentos
python seed_foods.py
```

**Iniciar el servidor:**

```powershell
uvicorn app.main:app --reload
```

✅ Si ves "Application startup complete", ¡funciona! El servidor está en http://localhost:8000

### Paso 3: Configurar el Frontend (App móvil)

```powershell
# Abre una NUEVA terminal (deja la otra corriendo)
cd frontend

# Instala las dependencias de Flutter
flutter pub get

# Verifica que todo esté bien
flutter doctor
```

**Configurar la conexión al servidor:**

Abre `frontend/lib/config/api_config.dart` y verifica que diga:

```dart
static const String baseUrl = 'http://localhost:8000';
```

**Ejecutar la app:**

```powershell
# Inicia la app (se abrirá en un emulador o navegador)
flutter run
```

## 📱 ¿Cómo usar la aplicación?

### Primera vez

1. **Registrarse**: Abre la app y crea una cuenta
2. **Completar perfil**: Añade tu peso, altura, edad, objetivo
3. **Explorar**: Navega por las diferentes secciones

### Crear una rutina

1. Ve a la pestaña **"Rutinas"**
2. Presiona el botón **"+"**
3. Dale un nombre a tu rutina (ej: "Pecho y Bíceps")
4. Agrega ejercicios de la biblioteca
5. Configura series y repeticiones
6. Guarda

### Registrar un entrenamiento

1. En **"Rutinas"**, selecciona la rutina
2. Presiona **"Iniciar Entrenamiento"**
3. Ve completando cada ejercicio
4. Marca las series completadas
5. Al terminar, presiona **"Finalizar"**

### Registrar comidas

1. Ve a **"Nutrición"**
2. Presiona **"+ Agregar Comida"**
3. Busca el alimento
4. Indica la cantidad en gramos
5. Guarda

### Ver tu progreso

1. Ve a **"Dashboard"**
2. Verás gráficas y estadísticas
3. Entrenamientos de la semana
4. Calorías consumidas
5. Cambio de peso

### Usar el Asistente IA (Premium)

1. Ve a **"Perfil"** → **"Asistente IA"**
2. Si no eres premium, verás cómo activarlo
3. Con premium activo:
   - **Rutinas**: Genera rutinas automáticas
   - **Chat**: Pregunta cualquier duda
   - **Comidas**: Obtén planes diarios

## 🔐 Activar Premium (Para Testing)

```sql
-- Conéctate a PostgreSQL
psql -U postgres -d fitness_app

-- Ejecuta este comando (cambia el ID por tu usuario)
UPDATE users SET is_premium = true WHERE id = 1;
```

## 📁 Estructura del Proyecto

```
fitness-app/
│
├── backend/                    # Servidor (Python)
│   ├── app/
│   │   ├── api/v1/endpoints/  # Rutas de la API
│   │   │   ├── auth.py        # Login y registro
│   │   │   ├── routines.py    # Rutinas y ejercicios
│   │   │   ├── nutrition.py   # Comidas y nutrición
│   │   │   ├── measurements.py # Mediciones
│   │   │   ├── dashboard.py   # Estadísticas
│   │   │   └── ai.py          # Funciones de IA
│   │   │
│   │   ├── models/            # Estructura de datos
│   │   │   ├── user.py        # Usuario
│   │   │   ├── exercise.py    # Ejercicios y entrenamientos
│   │   │   ├── nutrition.py   # Alimentos y comidas
│   │   │   └── measurements.py # Mediciones corporales
│   │   │
│   │   ├── schemas/           # Validación de datos
│   │   ├── core/              # Configuración y seguridad
│   │   └── db/                # Base de datos
│   │
│   ├── seed_exercises.py      # Script para añadir ejercicios
│   ├── seed_foods.py          # Script para añadir alimentos
│   ├── requirements.txt       # Dependencias Python
│   └── .env                   # Configuración (NO SUBIR A GITHUB)
│
└── frontend/                  # App móvil (Flutter)
    ├── lib/
    │   ├── models/            # Modelos de datos
    │   ├── services/          # Conexión con el backend
    │   ├── providers/         # Gestión de estado
    │   ├── screens/           # Pantallas de la app
    │   │   ├── auth/          # Login y registro
    │   │   ├── routines/      # Rutinas
    │   │   ├── workout/       # Entrenamientos
    │   │   ├── nutrition/     # Nutrición
    │   │   ├── measurements/  # Mediciones
    │   │   ├── profile/       # Perfil
    │   │   └── ai/            # Asistente IA
    │   │
    │   └── config/            # Configuración
    │
    └── pubspec.yaml           # Dependencias Flutter
```

## 🛠️ Solución de Problemas

### El servidor no inicia

**Error**: `ModuleNotFoundError`
- **Solución**: Activa el entorno virtual: `.\venv\Scripts\Activate.ps1`

**Error**: `connection refused`
- **Solución**: Verifica que PostgreSQL esté corriendo

**Error**: `database does not exist`
- **Solución**: Crea la base de datos: `createdb fitness_app`

### La app no se conecta

**Error**: `Failed to connect to localhost:8000`
- **Solución**: Verifica que el backend esté corriendo
- **Solución**: Revisa que `api_config.dart` tenga la URL correcta

### No puedo usar IA

**Error**: `403 Forbidden - Requiere Premium`
- **Solución**: Ejecuta el script SQL para activar premium

**Error**: `500 Internal Server Error` en endpoints de IA
- **Solución**: Verifica que `OPENAI_API_KEY` esté en `.env`

## 🔑 Obtener API Key de OpenAI

1. Ve a https://platform.openai.com
2. Crea una cuenta o inicia sesión
3. Ve a **API Keys** en tu perfil
4. Clic en **"Create new secret key"**
5. Copia la key (empieza con `sk-...`)
6. Pégala en tu archivo `.env`

**Nota**: Usar la API de OpenAI tiene costo, pero es muy económico (~$0.001 por rutina generada)

## 📊 Base de Datos

### Tablas principales

- **users**: Usuarios registrados
- **exercises**: Biblioteca de 36+ ejercicios
- **routines**: Rutinas creadas por usuarios
- **workout_logs**: Entrenamientos completados
- **foods**: Biblioteca de 36+ alimentos
- **meals**: Comidas registradas
- **body_measurements**: Mediciones corporales
- **daily_nutrition_summary**: Resumen nutricional diario

## 🎓 Tecnologías Usadas

### Backend
- **FastAPI**: Framework web moderno de Python
- **PostgreSQL**: Base de datos relacional
- **SQLAlchemy**: ORM (mapeo objeto-relacional)
- **OpenAI**: API de inteligencia artificial
- **JWT**: Tokens de autenticación

### Frontend
- **Flutter**: Framework multiplataforma
- **Provider**: Gestión de estado
- **HTTP**: Llamadas a la API

## 📝 Comandos Útiles

### Backend

```powershell
# Activar entorno virtual
.\venv\Scripts\Activate.ps1

# Iniciar servidor
uvicorn app.main:app --reload

# Ver documentación API
# Ve a: http://localhost:8000/docs

# Poblar ejercicios
python seed_exercises.py

# Poblar alimentos
python seed_foods.py
```

### Frontend

```powershell
# Instalar dependencias
flutter pub get

# Limpiar build
flutter clean

# Ejecutar app
flutter run

# Ejecutar tests
flutter test

# Ver dispositivos disponibles
flutter devices
```

### Base de Datos

```powershell
# Conectar a PostgreSQL
psql -U postgres

# Crear base de datos
createdb fitness_app

# Eliminar base de datos
dropdb fitness_app

# Ver tablas
\dt

# Ver usuarios
SELECT * FROM users;
```

## 🔒 Seguridad

### Archivo .env

**NUNCA** subas el archivo `.env` a GitHub. Contiene:
- Contraseñas de base de datos
- Claves secretas
- API Keys

Ya está incluido en `.gitignore` para evitar subirlo por error.

### Contraseñas

- Las contraseñas se guardan **encriptadas** con bcrypt
- Los tokens JWT expiran después de 30 minutos
- Usa contraseñas fuertes en producción

## 📞 Contacto y Soporte

Si tienes problemas:
1. Revisa la sección **"Solución de Problemas"**
2. Verifica los logs del servidor
3. Busca el error en Google
4. Pregunta a ChatGPT o Claude

## 🎯 Próximos Pasos

Ideas para mejorar la app:
- [ ] Añadir fotos de progreso
- [ ] Gráficas más detalladas
- [ ] Exportar datos a PDF
- [ ] Modo oscuro
- [ ] Notificaciones de recordatorio
- [ ] Sincronización en la nube
- [ ] Compartir rutinas con amigos

---

**¡Disfruta tu entrenamiento! 💪**
