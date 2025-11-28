# Fitness App Frontend

Aplicación Flutter para fitness con seguimiento de rutinas, nutrición y progreso.

## Requisitos Previos

- Flutter SDK >= 3.2.0
- Dart SDK >= 3.2.0
- Visual Studio (para Windows Desktop)
- Android Studio (opcional, para desarrollo Android)

## Instalación

### 1. Instalar Flutter SDK

Sigue las instrucciones en `SETUP_INSTRUCTIONS.md` para instalar Flutter en tu sistema.

### 2. Crear el proyecto Flutter

Una vez que Flutter esté instalado, ejecuta:

```powershell
cd frontend
flutter create --org com.fitnessapp --platforms=windows,android,ios .
```

Nota: Esto creará los archivos nativos de Flutter. Los archivos de código Dart ya están listos en `lib/`.

### 3. Instalar dependencias

```powershell
flutter pub get
```

### 4. Ejecutar la aplicación

Para Windows:
```powershell
flutter run -d windows
```

Para Android (requiere emulador o dispositivo):
```powershell
flutter run -d android
```

## Estructura del Proyecto

```
frontend/
├── lib/
│   ├── main.dart                     # Punto de entrada de la app
│   ├── config/
│   │   └── api_config.dart           # Configuración de endpoints del backend
│   ├── models/
│   │   └── user.dart                 # Modelo de usuario
│   ├── services/
│   │   └── auth_service.dart         # Servicio de autenticación
│   ├── providers/
│   │   └── auth_provider.dart        # Estado de autenticación
│   └── screens/
│       └── auth/
│           └── login_screen.dart     # Pantalla de login
├── pubspec.yaml                      # Dependencias del proyecto
└── README.md
```

## Características Implementadas

### ✅ Autenticación
- Login de usuarios
- Registro de usuarios (pendiente UI)
- Almacenamiento seguro de tokens
- Gestión de sesión

### 🚧 Próximas Funcionalidades
- Registro de usuarios (UI)
- Home screen con dashboard
- Catálogo de ejercicios
- Creación y gestión de rutinas
- Registro de entrenamientos
- Seguimiento nutricional
- Dashboard de progreso
- Perfil de usuario

## Configuración del Backend

La aplicación se conecta al backend FastAPI en `http://localhost:8000`.

Asegúrate de que:
1. El backend esté corriendo
2. PostgreSQL esté activo
3. El puerto 8000 esté disponible

## Dependencias Principales

- **provider**: Gestión de estado
- **http**: Comunicación con API REST
- **flutter_secure_storage**: Almacenamiento seguro de tokens
- **go_router**: Navegación declarativa (próximamente)
- **fl_chart**: Gráficos para dashboard
- **image_picker**: Selección de fotos de progreso

## Comandos Útiles

```powershell
# Verificar instalación de Flutter
flutter doctor

# Ver dispositivos disponibles
flutter devices

# Limpiar proyecto
flutter clean

# Obtener dependencias
flutter pub get

# Ejecutar en modo release (mejor rendimiento)
flutter run --release

# Compilar para Windows
flutter build windows

# Ver logs en tiempo real
flutter logs
```

## Notas de Desarrollo

- El backend debe estar corriendo en `http://localhost:8000`
- Los tokens se almacenan de forma segura usando `flutter_secure_storage`
- La app usa Material Design 3
- Compatible con Windows, Android e iOS

## Próximos Pasos

1. Implementar pantalla de registro
2. Crear navegación con go_router
3. Implementar home screen
4. Crear modelos para ejercicios, rutinas y nutrición
5. Implementar servicios para todas las funcionalidades
6. Diseñar pantallas de rutinas y ejercicios
7. Implementar dashboard con gráficos
8. Agregar funcionalidad de IA para generar rutinas
