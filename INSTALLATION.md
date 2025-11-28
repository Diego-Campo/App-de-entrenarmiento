# 🚀 Guía de Instalación Rápida

Esta guía te llevará paso a paso desde cero hasta tener la aplicación funcionando.

## ⏱️ Tiempo estimado: 30-45 minutos

---

## 📋 Parte 1: Instalar Programas Necesarios

### 1. Python (El lenguaje del backend)

**¿Qué es?** Un lenguaje de programación que hace que el servidor funcione.

**Instalación:**
1. Ve a https://www.python.org/downloads/
2. Descarga la versión 3.11 o superior
3. **MUY IMPORTANTE**: Durante la instalación, marca la casilla "Add Python to PATH"
4. Clic en "Install Now"

**Verificar:**
```powershell
python --version
# Deberías ver: Python 3.11.x
```

---

### 2. PostgreSQL (La base de datos)

**¿Qué es?** El programa que guarda todos tus datos (usuarios, ejercicios, comidas, etc.)

**Instalación:**
1. Ve a https://www.postgresql.org/download/windows/
2. Descarga el instalador
3. Durante la instalación:
   - **Puerto**: Deja 5432 (default)
   - **Contraseña**: Elige una y **APÚNTALA** (la necesitarás)
   - Marca todas las opciones de componentes

**Verificar:**
```powershell
psql --version
# Deberías ver: psql (PostgreSQL) 14.x
```

---

### 3. Flutter (Para la app móvil)

**¿Qué es?** El framework para crear la aplicación que verás en tu teléfono.

**Instalación:**
1. Ve a https://flutter.dev/docs/get-started/install/windows
2. Descarga el archivo ZIP
3. Extrae en `C:\src\flutter`
4. Agrega a PATH:
   - Busca "Variables de entorno" en Windows
   - Edita "Path"
   - Agrega `C:\src\flutter\bin`

**Verificar:**
```powershell
flutter doctor
# Sigue las instrucciones para resolver cualquier problema
```

---

### 4. Git (Control de versiones)

**¿Qué es?** Para descargar el código de GitHub y hacer commits.

**Instalación:**
1. Ve a https://git-scm.com/download/win
2. Descarga e instala con opciones por defecto

**Verificar:**
```powershell
git --version
# Deberías ver: git version 2.x.x
```

---

## 📥 Parte 2: Descargar el Proyecto

```powershell
# 1. Abre PowerShell
# 2. Navega a donde quieres el proyecto
cd C:\Users\TuUsuario\Documents

# 3. Clona el repositorio (reemplaza con tu URL)
git clone https://github.com/tu-usuario/fitness-app.git

# 4. Entra a la carpeta
cd fitness-app
```

---

## 🔧 Parte 3: Configurar el Backend

### 3.1. Crear entorno virtual

```powershell
# Ve a la carpeta backend
cd backend

# Crea un entorno virtual (espacio aislado para Python)
python -m venv venv

# Activa el entorno
.\venv\Scripts\Activate.ps1

# Verás (venv) al inicio de la línea
```

### 3.2. Instalar dependencias

```powershell
# Instala todas las librerías necesarias
pip install -r requirements.txt

# Esto tomará 1-2 minutos
```

### 3.3. Configurar variables de entorno

```powershell
# Copia el archivo de ejemplo
copy .env.example .env

# Abre .env con Notepad
notepad .env
```

**Edita el archivo .env:**

```env
# IMPORTANTE: Cambia estos valores

# 1. Contraseña de PostgreSQL (la que elegiste al instalar)
DATABASE_URL=postgresql+asyncpg://postgres:TU_CONTRASEÑA_AQUI@localhost:5432/fitness_app

# 2. Clave secreta (puede ser cualquier texto largo y aleatorio)
SECRET_KEY=mi-super-clave-secreta-123456789-abcdefg-cambiame

# 3. Configuración JWT
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# 4. OpenAI (solo si quieres IA - opcional)
OPENAI_API_KEY=sk-tu-api-key-aqui
```

### 3.4. Crear la base de datos

```powershell
# Abre una nueva terminal PowerShell (deja la otra abierta)
# Conéctate a PostgreSQL
psql -U postgres

# Te pedirá la contraseña que elegiste
# Una vez dentro, crea la base de datos:
CREATE DATABASE fitness_app;

# Sal de psql
\q
```

### 3.5. Poblar con datos iniciales

```powershell
# Vuelve a la terminal donde está activado (venv)
# Agrega los ejercicios
python seed_exercises.py

# Agrega los alimentos
python seed_foods.py

# Deberías ver mensajes de confirmación
```

### 3.6. Iniciar el servidor

```powershell
# Inicia el backend
uvicorn app.main:app --reload

# Verás algo como:
# INFO:     Application startup complete.
# INFO:     Uvicorn running on http://127.0.0.1:8000
```

✅ **¡El backend está funcionando!**

**Prueba:** Abre http://localhost:8000/docs en tu navegador
- Deberías ver la documentación de la API

---

## 📱 Parte 4: Configurar el Frontend

### 4.1. Instalar dependencias

```powershell
# Abre una NUEVA terminal PowerShell (deja el backend corriendo)
# Ve a la carpeta frontend
cd frontend

# Instala las dependencias
flutter pub get
```

### 4.2. Verificar configuración

```powershell
# Verifica que Flutter esté bien configurado
flutter doctor

# Si hay problemas, sigue las instrucciones
```

### 4.3. Configurar conexión al backend

Abre el archivo: `lib/config/api_config.dart`

Verifica que tenga:
```dart
class ApiConfig {
  static const String baseUrl = 'http://localhost:8000';
}
```

### 4.4. Ejecutar la aplicación

```powershell
# Ejecuta la app
flutter run

# Elige dónde ejecutar:
# [1] Chrome (navegador web)
# [2] Windows (app de escritorio)
# [3] Emulador Android (si lo tienes)

# Escribe el número y presiona Enter
```

✅ **¡La app está funcionando!**

---

## 🎉 Parte 5: Probar Todo

### 5.1. Registrarte

1. En la app, clic en "Registrarse"
2. Llena el formulario:
   - Username: tu_usuario
   - Email: tu@email.com
   - Contraseña: (elige una)
3. Clic en "Registrar"

### 5.2. Completar perfil

1. Inicia sesión
2. Ve a "Perfil"
3. Clic en "Información personal"
4. Llena tus datos:
   - Nombre
   - Género
   - Fecha de nacimiento
   - Altura y peso
   - Objetivo fitness
   - Nivel de actividad
5. Guarda

### 5.3. Crear una rutina

1. Ve a "Rutinas"
2. Clic en "+" (abajo a la derecha)
3. Nombre: "Mi Primera Rutina"
4. Clic en "Agregar Ejercicios"
5. Selecciona algunos ejercicios
6. Configura series y reps
7. Guarda

### 5.4. Registrar comida

1. Ve a "Nutrición"
2. Clic en "+ Agregar Comida"
3. Busca un alimento (ej: "Pechuga de pollo")
4. Cantidad: 150g
5. Guarda

### 5.5. Ver dashboard

1. Ve a "Dashboard"
2. Verás estadísticas de:
   - Entrenamientos de la semana
   - Calorías consumidas hoy
   - Tu peso actual
   - Progreso semanal

---

## 🤖 Parte 6: Activar IA (Opcional)

### 6.1. Obtener API Key de OpenAI

1. Ve a https://platform.openai.com
2. Crea cuenta / Inicia sesión
3. Ve a "API Keys"
4. Clic en "Create new secret key"
5. Copia la key (empieza con `sk-...`)
6. Pégala en tu `.env`:
   ```env
   OPENAI_API_KEY=sk-la-key-que-copiaste
   ```

### 6.2. Activar Premium

```powershell
# Conéctate a la base de datos
psql -U postgres -d fitness_app

# Ejecuta este comando (reemplaza 1 con tu ID de usuario)
UPDATE users SET is_premium = true WHERE id = 1;

# Sal
\q
```

### 6.3. Reiniciar backend

```powershell
# En la terminal del backend, presiona Ctrl+C
# Vuelve a iniciar
uvicorn app.main:app --reload
```

### 6.4. Probar IA

1. Ve a "Perfil" → "Asistente IA"
2. Ahora deberías tener acceso
3. Prueba:
   - **Rutinas**: Genera una rutina automática
   - **Chat**: Pregunta algo como "¿Cuánta proteína necesito?"
   - **Comidas**: Obtén un plan diario

---

## ❌ Solución de Problemas Comunes

### Error: "Python no reconocido"
**Solución:** No agregaste Python a PATH. Reinstala marcando esa opción.

### Error: "psql no reconocido"
**Solución:** Reinicia PowerShell después de instalar PostgreSQL.

### Error: "connection refused localhost:8000"
**Solución:** El backend no está corriendo. Inicia con `uvicorn app.main:app --reload`

### Error: "database does not exist"
**Solución:** Crea la base de datos con `CREATE DATABASE fitness_app;`

### Error: "authentication failed"
**Solución:** La contraseña en `.env` no coincide con PostgreSQL.

### Error: "OPENAI_API_KEY not found"
**Solución:** Agrega tu API key en el archivo `.env`

### Flutter no encuentra dispositivos
**Solución:** Ejecuta `flutter doctor` y sigue las instrucciones.

---

## 📞 ¿Necesitas Ayuda?

Si algo no funciona:

1. **Lee el error completo** - Copia y pégalo en Google
2. **Revisa esta guía** - Asegúrate de no haber saltado pasos
3. **Reinicia todo** - A veces ayuda cerrar y reabrir
4. **Pregunta a IA** - Copia el error en ChatGPT o Claude

---

## ✅ Checklist Final

- [ ] Python instalado y funcionando
- [ ] PostgreSQL instalado y funcionando
- [ ] Flutter instalado y funcionando
- [ ] Git instalado
- [ ] Proyecto clonado
- [ ] Backend configurado (.env editado)
- [ ] Base de datos creada
- [ ] Datos iniciales cargados (ejercicios y alimentos)
- [ ] Backend corriendo en http://localhost:8000
- [ ] Frontend corriendo
- [ ] Cuenta de usuario creada
- [ ] Perfil completado
- [ ] Todo funciona ✨

---

**¡Listo! Ahora puedes empezar a usar tu app de fitness 💪**
