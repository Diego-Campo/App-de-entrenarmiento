# Instrucciones de Instalación de Flutter

## 1. Instalar Flutter SDK

### Descargar Flutter
1. Ve a: https://docs.flutter.dev/get-started/install/windows
2. Descarga el archivo ZIP de Flutter SDK
3. Extrae el contenido en `C:\src\flutter` (o tu ubicación preferida)
   - **IMPORTANTE**: NO uses carpetas con espacios o caracteres especiales

### Agregar Flutter al PATH
1. Presiona `Windows + R` y escribe `sysdm.cpl`
2. Ve a la pestaña "Opciones avanzadas"
3. Haz clic en "Variables de entorno"
4. En "Variables del sistema", selecciona `Path` y haz clic en "Editar"
5. Haz clic en "Nuevo" y agrega: `C:\src\flutter\bin`
6. Haz clic en "Aceptar" en todas las ventanas

### Reiniciar PowerShell
Cierra y vuelve a abrir PowerShell para que reconozca el comando `flutter`

## 2. Instalar Dependencias de Desarrollo

### Visual Studio (Para Windows Desktop)
1. Descarga Visual Studio Community: https://visualstudio.microsoft.com/downloads/
2. Durante la instalación, selecciona:
   - "Desktop development with C++"
3. Esto te permitirá compilar apps de Windows con Flutter

### Android Studio (Opcional - Para Android)
Si quieres desarrollar para Android:
1. Descarga Android Studio: https://developer.android.com/studio
2. Instala el Android SDK
3. Configura un emulador Android

## 3. Verificar Instalación

Abre una nueva terminal PowerShell y ejecuta:

```powershell
flutter doctor
```

Este comando verificará si todo está correctamente instalado y te mostrará qué falta.

## 4. Configurar el Proyecto Flutter

Una vez que Flutter esté instalado, navega a la carpeta del proyecto:

```powershell
cd "c:\Users\USUARIO\OneDrive\Escritorio\Proyectos\App de entrenarmiento\frontend"
```

### Crear el proyecto Flutter
```powershell
flutter create --org com.fitnessapp --platforms=windows,android,ios .
```

### Instalar dependencias
```powershell
flutter pub get
```

### Ejecutar en modo desarrollo (Windows)
```powershell
flutter run -d windows
```

## 5. Estructura del Proyecto

El proyecto tendrá esta estructura:

```
frontend/
├── lib/
│   ├── main.dart                 # Punto de entrada
│   ├── config/
│   │   └── api_config.dart       # Configuración del backend
│   ├── models/                   # Modelos de datos
│   │   ├── user.dart
│   │   ├── exercise.dart
│   │   ├── routine.dart
│   │   ├── nutrition.dart
│   │   └── measurement.dart
│   ├── services/                 # Servicios de API
│   │   ├── auth_service.dart
│   │   ├── exercise_service.dart
│   │   ├── routine_service.dart
│   │   ├── nutrition_service.dart
│   │   └── measurement_service.dart
│   ├── providers/                # Estado de la app (Provider)
│   │   ├── auth_provider.dart
│   │   └── theme_provider.dart
│   ├── screens/                  # Pantallas
│   │   ├── auth/
│   │   │   ├── login_screen.dart
│   │   │   └── register_screen.dart
│   │   ├── home/
│   │   │   └── home_screen.dart
│   │   ├── routines/
│   │   │   ├── routines_list_screen.dart
│   │   │   ├── routine_detail_screen.dart
│   │   │   └── workout_log_screen.dart
│   │   ├── nutrition/
│   │   │   ├── nutrition_screen.dart
│   │   │   └── meal_log_screen.dart
│   │   ├── dashboard/
│   │   │   └── dashboard_screen.dart
│   │   └── profile/
│   │       └── profile_screen.dart
│   └── widgets/                  # Componentes reutilizables
│       ├── custom_button.dart
│       ├── custom_textfield.dart
│       └── exercise_card.dart
├── pubspec.yaml                  # Dependencias
└── README.md
```

## 6. Próximos Pasos

Una vez instalado Flutter:
1. Verifica con `flutter doctor`
2. Crea el proyecto con `flutter create`
3. Ejecuta `flutter pub get`
4. Prueba la app con `flutter run -d windows`

## Notas Importantes

- El backend debe estar corriendo en `http://localhost:8000`
- Asegúrate de que PostgreSQL esté activo
- La app se conectará automáticamente al backend local
