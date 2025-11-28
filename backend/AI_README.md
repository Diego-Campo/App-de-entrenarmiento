# Sistema de Asistente IA Premium

## Descripción

El sistema de IA es una funcionalidad **premium** que proporciona:
- 🏋️ **Generación automática de rutinas** personalizadas
- 💬 **Chat asistente fitness** para resolver dudas
- 🍽️ **Sugerencias de comidas** basadas en objetivos nutricionales

## Configuración

### 1. Obtener API Key de OpenAI

1. Ve a [platform.openai.com](https://platform.openai.com)
2. Crea una cuenta o inicia sesión
3. Ve a API Keys y genera una nueva key
4. Copia la key (empieza con `sk-...`)

### 2. Configurar Backend

Edita el archivo `.env` en el backend:

```env
OPENAI_API_KEY=sk-tu-api-key-aqui
```

### 3. Habilitar Premium para Testing

Para probar las funciones de IA, actualiza manualmente el campo `is_premium` en la base de datos:

```sql
UPDATE users SET is_premium = true WHERE id = 1;
```

O desde Python:

```python
# En el backend
from app.db.session import SessionLocal
from app.models.user import User

db = SessionLocal()
user = db.query(User).filter(User.id == 1).first()
user.is_premium = True
db.commit()
```

## Uso

### Generador de Rutinas

1. Navega a **Perfil → Asistente IA**
2. Si eres premium, verás 3 tabs: Rutinas, Chat, Comidas
3. En **Rutinas**, completa el formulario:
   - Tipo de gimnasio (gym/casa/exterior/calistenia)
   - Objetivo (perder peso/ganar músculo/mantener/resistencia)
   - Nivel (principiante/intermedio/avanzado)
   - Días por semana (1-7)
   - Minutos por sesión
   - Lesiones/limitaciones (opcional)
   - Notas adicionales (opcional)
4. Presiona **"Generar Rutina con IA"**
5. La IA creará una rutina completa con:
   - Nombre y descripción
   - Ejercicios por día (nombre, series, reps, descanso)
   - Duración estimada
   - Músculos trabajados
   - Consejos de nutrición y recuperación

### Chat Asistente

1. En la tab **Chat**
2. Selecciona un contexto (Nutrición/Entrenamiento) o deja general
3. Escribe tu pregunta, ejemplos:
   - "¿Cómo mejorar mi técnica en sentadillas?"
   - "¿Cuánta proteína necesito al día?"
   - "Dame consejos para mantenerme motivado"
4. El asistente responderá con información personalizada
5. Puedes mantener una conversación continua

### Sugerencias de Comidas

1. En la tab **Comidas**
2. La IA genera automáticamente un plan diario completo:
   - Desayuno
   - Snack mañana
   - Almuerzo
   - Snack tarde
   - Cena
3. Cada comida incluye:
   - Nombre del plato
   - Ingredientes con cantidades
   - Valores nutricionales (calorías, proteínas, carbos, grasas)
   - Tiempo de preparación

## Características Premium

### Verificación de Acceso

El backend verifica automáticamente si el usuario es premium:

```python
# En cada endpoint de IA
user = await verify_premium_user(user_id, db)
# Si no es premium, retorna 403 Forbidden
```

### Gate en Frontend

Si el usuario no es premium, verá:
- Mensaje explicando los beneficios
- Lista de funciones premium
- Botón "Obtener Premium" (próximamente sistema de pagos)

## Estructura del Código

### Backend

```
backend/app/
├── api/v1/endpoints/ai.py          # Endpoints de IA
│   ├── /generate-routine            # POST - Generar rutina
│   ├── /chat                        # POST - Chat asistente
│   └── /suggest-meals               # POST - Sugerir comidas
├── core/security.py                 # Verificación premium
└── schemas/ai.py                    # Modelos de datos
```

### Frontend

```
frontend/lib/
├── models/ai.dart                   # Modelos de IA
├── services/ai_service.dart         # Cliente HTTP
├── providers/ai_provider.dart       # Estado global
└── screens/ai/
    ├── ai_screen.dart               # Screen principal + rutinas
    ├── ai_chat_screen.dart          # Chat
    └── ai_meals_screen.dart         # Comidas
```

## Modelos de IA

### Modelo GPT Usado

Actualmente: **gpt-4o-mini**
- Rápido y económico
- Buena calidad para fitness
- Aprox $0.15 por 1M tokens input

Puedes cambiar a `gpt-4` o `gpt-4-turbo` para mejor calidad en `ai.py`:

```python
response = openai.ChatCompletion.create(
    model="gpt-4",  # Cambiar aquí
    messages=[...],
)
```

## Costos Estimados

Con gpt-4o-mini:
- Generación de rutina: ~$0.001-0.003 por rutina
- Chat: ~$0.0001-0.0005 por mensaje
- Plan de comidas: ~$0.001-0.002 por plan

Para 1000 usuarios activos/mes:
- Estimado: $5-15 USD/mes

## Próximas Funcionalidades

- [ ] Sistema de suscripciones (Stripe/PayPal)
- [ ] Historial de rutinas generadas
- [ ] Guardar rutinas generadas
- [ ] Exportar planes de comidas
- [ ] Análisis de progreso con IA
- [ ] Recomendaciones personalizadas basadas en historial

## Seguridad

⚠️ **IMPORTANTE:**
- Nunca commits tu OPENAI_API_KEY
- Usa variables de entorno
- Implementa rate limiting en producción
- Valida inputs del usuario
- El archivo `.env` está en `.gitignore`

## Troubleshooting

### Error 403: "Requiere suscripción Premium"
- Verifica que `user.is_premium = true` en la DB

### Error 500: OpenAI API
- Verifica que `OPENAI_API_KEY` esté configurada
- Verifica saldo en tu cuenta OpenAI
- Revisa logs del backend para más detalles

### Rutina no se genera
- Revisa la consola del backend
- Puede ser rate limit de OpenAI
- Verifica formato del prompt

### Chat no responde
- Asegúrate de tener conexión a internet
- Verifica logs del backend
- Puede ser timeout (ajusta en ai_service.dart)

## Soporte

Para problemas con:
- OpenAI: [platform.openai.com/docs](https://platform.openai.com/docs)
- App: Revisa logs en backend console
- DB: Verifica `is_premium` field
