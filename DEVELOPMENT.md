# 🔧 Guía de Desarrollo

Esta guía es para ti que quieres entender cómo funciona el código y hacer modificaciones.

## 📚 Conceptos Básicos

### ¿Qué es una API REST?

Es como un **restaurante**:
- **Frontend** (cliente): Eres tú pidiendo comida
- **Backend** (cocina): Prepara lo que pediste
- **Base de datos** (almacén): Donde están los ingredientes

**Ejemplo:**
```
Frontend dice: "Dame todos los ejercicios de pecho"
Backend dice: "Ok, busco en la base de datos..."
Base de datos: "Aquí están: Bench Press, Push-ups, etc."
Backend responde: "Aquí tienes tu lista"
```

### ¿Cómo se comunican?

Usan **HTTP** (el mismo protocolo de internet):
- **GET**: Pedir datos (como leer)
- **POST**: Crear algo nuevo
- **PUT**: Actualizar algo existente
- **DELETE**: Eliminar

---

## 🏗️ Arquitectura del Backend

### Estructura de carpetas

```
backend/app/
├── main.py              # Punto de entrada (inicia el servidor)
├── api/v1/
│   ├── router.py        # Registra todas las rutas
│   └── endpoints/       # Cada archivo = un módulo
│       ├── auth.py      # Login, registro
│       ├── users.py     # Perfil de usuario
│       ├── exercises.py # Ejercicios
│       ├── routines.py  # Rutinas
│       ├── nutrition.py # Nutrición
│       ├── measurements.py
│       ├── dashboard.py
│       └── ai.py        # Funciones de IA
│
├── models/              # Estructura de las tablas
│   ├── user.py
│   ├── exercise.py
│   ├── nutrition.py
│   └── measurements.py
│
├── schemas/             # Validación de datos
│   └── (mismo nombre que models)
│
├── core/
│   ├── config.py        # Configuración (lee .env)
│   └── security.py      # JWT, contraseñas
│
└── db/
    ├── base.py          # Base para modelos
    └── session.py       # Conexión a base de datos
```

### Flujo de una petición

**Ejemplo: Crear una rutina**

1. **Frontend** envía:
   ```
   POST /api/v1/routines
   {
     "name": "Mi rutina",
     "gym_type": "commercial",
     "difficulty": "intermediate"
   }
   ```

2. **Router** (`router.py`) dirige a → `endpoints/routines.py`

3. **Endpoint** recibe la petición:
   ```python
   @router.post("/", response_model=RoutineResponse)
   async def create_routine(
       routine: RoutineCreate,  # Valida con schema
       user_id: int = Depends(get_current_user_id),  # Auth
       db: AsyncSession = Depends(get_db)  # Base de datos
   ):
   ```

4. **Schema** (`schemas/exercise.py`) valida que los datos sean correctos

5. **Model** (`models/exercise.py`) crea el objeto para la base de datos:
   ```python
   new_routine = Routine(
       name=routine.name,
       user_id=user_id,
       gym_type=routine.gym_type,
       ...
   )
   ```

6. **Database** guarda:
   ```python
   db.add(new_routine)
   await db.commit()
   ```

7. **Response** devuelve al frontend:
   ```json
   {
     "id": 1,
     "name": "Mi rutina",
     "created_at": "2024-11-28T10:30:00"
   }
   ```

---

## 🎨 Arquitectura del Frontend

### Estructura de carpetas

```
frontend/lib/
├── main.dart            # Punto de entrada
├── config/
│   └── api_config.dart  # URL del backend
│
├── models/              # Clases que representan datos
│   ├── user.dart
│   ├── routine.dart
│   ├── workout.dart
│   ├── nutrition.dart
│   ├── measurement.dart
│   ├── dashboard.dart
│   └── ai.dart
│
├── services/            # Comunicación con el backend
│   ├── auth_service.dart
│   ├── routine_service.dart
│   ├── workout_service.dart
│   ├── nutrition_service.dart
│   ├── measurement_service.dart
│   ├── dashboard_service.dart
│   ├── user_service.dart
│   └── ai_service.dart
│
├── providers/           # Estado global (datos compartidos)
│   ├── auth_provider.dart
│   ├── routine_provider.dart
│   ├── workout_provider.dart
│   ├── nutrition_provider.dart
│   ├── measurement_provider.dart
│   ├── dashboard_provider.dart
│   └── ai_provider.dart
│
└── screens/             # Pantallas de la app
    ├── auth/
    │   ├── login_screen.dart
    │   └── register_screen.dart
    ├── home/
    │   └── home_screen.dart
    ├── routines/
    ├── workout/
    ├── nutrition/
    ├── measurements/
    ├── profile/
    └── ai/
```

### Patrón Provider

**¿Qué es?** Una forma de compartir datos entre pantallas.

**Ejemplo: mostrar el nombre del usuario en varias pantallas**

```dart
// 1. Provider (tiene los datos)
class AuthProvider with ChangeNotifier {
  User? _user;
  
  User? get user => _user;
  
  Future<void> loadUser() async {
    _user = await _authService.getProfile();
    notifyListeners();  // Avisa que cambió
  }
}

// 2. Registrar en main.dart
MultiProvider(
  providers: [
    ChangeNotifierProvider(create: (_) => AuthProvider()),
  ],
  child: MyApp(),
)

// 3. Usar en cualquier pantalla
class ProfileScreen extends StatelessWidget {
  Widget build(BuildContext context) {
    final authProvider = Provider.of<AuthProvider>(context);
    return Text('Hola ${authProvider.user?.fullName}');
  }
}
```

### Flujo de datos

**Ejemplo: Ver mis rutinas**

1. **Screen** (`routines_list_screen.dart`):
   ```dart
   initState() {
     Provider.of<RoutineProvider>(context).loadRoutines();
   }
   ```

2. **Provider** (`routine_provider.dart`):
   ```dart
   Future<void> loadRoutines() async {
     _routines = await _routineService.getRoutines(token);
     notifyListeners();
   }
   ```

3. **Service** (`routine_service.dart`):
   ```dart
   Future<List<Routine>> getRoutines(String token) async {
     final response = await http.get(
       Uri.parse('$baseUrl/routines'),
       headers: {'Authorization': 'Bearer $token'}
     );
     return (json.decode(response.body) as List)
         .map((e) => Routine.fromJson(e))
         .toList();
   }
   ```

4. **Backend** responde con JSON

5. **Model** convierte JSON a objeto:
   ```dart
   factory Routine.fromJson(Map<String, dynamic> json) {
     return Routine(
       id: json['id'],
       name: json['name'],
       ...
     );
   }
   ```

6. **Provider** actualiza estado y **Screen** se redibuja automáticamente

---

## 🗄️ Base de Datos

### Tablas principales

**users**
```sql
id | username | email | hashed_password | first_name | ... | is_premium
```

**exercises**
```sql
id | name | name_es | muscle_group | equipment | difficulty | ...
```

**routines**
```sql
id | user_id | name | gym_type | difficulty | created_at | ...
```

**routine_exercises**
```sql
id | routine_id | exercise_id | sets | reps | weight_kg | rest_seconds | ...
```

**workout_logs**
```sql
id | user_id | routine_id | started_at | finished_at | duration_minutes | ...
```

**foods**
```sql
id | name | category | calories | protein_g | carbs_g | fat_g | ...
```

**meals**
```sql
id | user_id | food_id | quantity_g | meal_type | consumed_at | ...
```

### Relaciones

```
User (1) ──→ (*) Routines
Routine (1) ──→ (*) RoutineExercises
Exercise (1) ──→ (*) RoutineExercises

User (1) ──→ (*) WorkoutLogs
WorkoutLog (1) ──→ (*) ExerciseLogs

User (1) ──→ (*) Meals
Food (1) ──→ (*) Meals

User (1) ──→ (*) BodyMeasurements
```

---

## 🔐 Autenticación (JWT)

### ¿Cómo funciona?

1. **Login**: Usuario envía username y contraseña
2. **Backend** verifica y devuelve un **token** (texto largo):
   ```
   eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
   ```
3. **Frontend** guarda el token
4. **Cada petición** incluye el token:
   ```
   Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
   ```
5. **Backend** valida el token y sabe quién eres

### En el código

**Backend** (`core/security.py`):
```python
def create_access_token(data: dict):
    # Crea token que expira en 30 minutos
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=30)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm="HS256")

async def get_current_user_id(token: str = Depends(oauth2_scheme)):
    # Extrae el user_id del token
    payload = decode_token(token)
    return int(payload.get("sub"))
```

**Frontend** (`auth_provider.dart`):
```dart
Future<void> login(String username, String password) async {
  final response = await _authService.login(username, password);
  _token = response['access_token'];
  await _saveToken(_token);  // Guarda en el dispositivo
}

String? get token => _token;  // Para usar en otras peticiones
```

---

## 🤖 Sistema de IA

### OpenAI Integration

**Backend** (`endpoints/ai.py`):
```python
response = openai.ChatCompletion.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "Eres un entrenador..."},
        {"role": "user", "content": prompt}
    ],
    temperature=0.7,
    max_tokens=2000
)
```

**Cómo funciona:**
1. Construyes un **prompt** (instrucción para la IA)
2. Llamas a la API de OpenAI
3. La IA genera una respuesta
4. Parseas la respuesta (generalmente JSON)
5. Devuelves al frontend

### Verificación Premium

```python
async def verify_premium_user(user_id: int, db: AsyncSession):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    user = result.scalar_one_or_none()
    
    if not user.is_premium:
        raise HTTPException(
            status_code=403,
            detail="Requiere suscripción Premium"
        )
    
    return user
```

---

## 🛠️ Cómo Agregar una Nueva Función

### Ejemplo: Agregar "Favoritos" a ejercicios

#### Backend

**1. Modelo** (`models/exercise.py`):
```python
class ExerciseFavorite(Base):
    __tablename__ = "exercise_favorites"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"))
    exercise_id: Mapped[int] = mapped_column(Integer, ForeignKey("exercises.id"))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
```

**2. Schema** (`schemas/exercise.py`):
```python
class ExerciseFavoriteCreate(BaseModel):
    exercise_id: int

class ExerciseFavoriteResponse(BaseModel):
    id: int
    exercise_id: int
    created_at: datetime
```

**3. Endpoint** (`endpoints/exercises.py`):
```python
@router.post("/favorites", response_model=ExerciseFavoriteResponse)
async def add_favorite(
    favorite: ExerciseFavoriteCreate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    new_fav = ExerciseFavorite(
        user_id=user_id,
        exercise_id=favorite.exercise_id
    )
    db.add(new_fav)
    await db.commit()
    return new_fav

@router.get("/favorites", response_model=List[ExerciseResponse])
async def get_favorites(
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    # Query para obtener ejercicios favoritos
    ...
```

#### Frontend

**1. Model** (`models/routine.dart`):
```dart
class ExerciseFavorite {
  final int id;
  final int exerciseId;
  final DateTime createdAt;

  ExerciseFavorite({
    required this.id,
    required this.exerciseId,
    required this.createdAt,
  });

  factory ExerciseFavorite.fromJson(Map<String, dynamic> json) {
    return ExerciseFavorite(
      id: json['id'],
      exerciseId: json['exercise_id'],
      createdAt: DateTime.parse(json['created_at']),
    );
  }
}
```

**2. Service** (`services/routine_service.dart`):
```dart
Future<void> addFavorite(int exerciseId, String token) async {
  await http.post(
    Uri.parse('$baseUrl/exercises/favorites'),
    headers: {
      'Authorization': 'Bearer $token',
      'Content-Type': 'application/json',
    },
    body: json.encode({'exercise_id': exerciseId}),
  );
}

Future<List<Exercise>> getFavorites(String token) async {
  final response = await http.get(
    Uri.parse('$baseUrl/exercises/favorites'),
    headers: {'Authorization': 'Bearer $token'},
  );
  return (json.decode(response.body) as List)
      .map((e) => Exercise.fromJson(e))
      .toList();
}
```

**3. Provider** (`providers/routine_provider.dart`):
```dart
List<Exercise> _favorites = [];
List<Exercise> get favorites => _favorites;

Future<void> loadFavorites() async {
  _favorites = await _routineService.getFavorites(token);
  notifyListeners();
}

Future<void> toggleFavorite(int exerciseId) async {
  await _routineService.addFavorite(exerciseId, token);
  await loadFavorites();
}
```

**4. UI** (agregar ícono de estrella en lista de ejercicios):
```dart
IconButton(
  icon: Icon(
    isFavorite ? Icons.star : Icons.star_border,
    color: isFavorite ? Colors.amber : null,
  ),
  onPressed: () {
    Provider.of<RoutineProvider>(context, listen: false)
        .toggleFavorite(exercise.id);
  },
)
```

---

## 🧪 Testing

### Backend

```python
# tests/test_auth.py
def test_register():
    response = client.post("/api/v1/auth/register", json={
        "username": "testuser",
        "email": "test@example.com",
        "password": "password123"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()
```

### Frontend

```dart
// test/widget_test.dart
testWidgets('Login screen has email and password fields', 
  (WidgetTester tester) async {
  await tester.pumpWidget(LoginScreen());
  
  expect(find.byType(TextField), findsNWidgets(2));
  expect(find.text('Email'), findsOneWidget);
  expect(find.text('Password'), findsOneWidget);
});
```

---

## 📝 Convenciones de Código

### Python (Backend)

- **Nombres de variables**: `snake_case`
- **Clases**: `PascalCase`
- **Constantes**: `UPPER_CASE`
- **Funciones**: `snake_case`

```python
# Bien
class UserModel:
    def get_user_by_id(user_id: int):
        MAX_RETRIES = 3
        ...

# Mal
class user_model:
    def GetUserByID(UserID: int):
        maxRetries = 3
        ...
```

### Dart (Frontend)

- **Variables**: `camelCase`
- **Clases**: `PascalCase`
- **Constantes**: `camelCase` o `UPPER_CASE`
- **Archivos**: `snake_case.dart`

```dart
// Bien
class UserModel {
  final String firstName;
  static const int maxRetries = 3;
  
  void getUserById() {}
}

// Mal
class user_model {
  final String FirstName;
  
  void get_user_by_id() {}
}
```

---

## 🔍 Debugging

### Backend

**Ver logs:**
```powershell
# El servidor muestra logs automáticamente
uvicorn app.main:app --reload --log-level debug
```

**Agregar prints:**
```python
print(f"Usuario: {user_id}, Datos: {data}")
```

**Usar debugger:**
```python
import pdb; pdb.set_trace()  # Pausa aquí
```

### Frontend

**Ver logs:**
```dart
print('Datos recibidos: $data');
debugPrint('Usuario: ${user.fullName}');
```

**Flutter DevTools:**
```powershell
flutter run
# Presiona 'v' para abrir DevTools en el navegador
```

---

**¡Ahora puedes modificar y expandir la app! 🚀**

Si tienes dudas, revisa los archivos existentes como referencia.
