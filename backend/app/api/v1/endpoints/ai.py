"""
Endpoints de IA
===============
Asistente inteligente para rutinas y consejos.
"""

import os
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import openai

from app.db.session import get_db
from app.core.security import get_current_user_id
from app.models.user import User
from app.models.exercise import Exercise
from app.schemas.ai import (
    AIRoutineRequest, 
    AIRoutineResponse, 
    AIChatRequest, 
    AIChatResponse,
    AIExerciseSuggestion,
    AIDayRoutine
)

router = APIRouter()

# Configurar OpenAI (la API key debe estar en variables de entorno)
openai.api_key = os.getenv("OPENAI_API_KEY")


async def verify_premium_user(user_id: int, db: AsyncSession) -> User:
    """Verificar que el usuario sea premium."""
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    
    if not user.is_premium:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Esta funcionalidad requiere suscripción Premium. ¡Actualiza tu cuenta para acceder a las funciones de IA!"
        )
    
    return user


@router.post("/generate-routine", response_model=AIRoutineResponse)
async def generate_routine(
    request: AIRoutineRequest,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Generar rutina personalizada con IA (Premium)."""
    
    # Verificar que el usuario sea premium
    user = await verify_premium_user(user_id, db)
    
    # Obtener ejercicios disponibles de la base de datos
    result = await db.execute(
        select(Exercise).where(Exercise.is_active == True)
    )
    exercises = result.scalars().all()
    
    # Crear el prompt para OpenAI
    prompt = f"""Eres un entrenador personal experto. Genera una rutina de entrenamiento personalizada.

Perfil del usuario:
- Tipo de gimnasio: {request.gym_type.value}
- Objetivo: {request.fitness_goal.value}
- Nivel: {request.difficulty.value}
- Días por semana: {request.days_per_week}
- Duración por sesión: {request.session_duration_minutes} minutos
- Áreas de enfoque: {', '.join(request.focus_areas) if request.focus_areas else 'General'}
- Limitaciones: {request.injuries_or_limitations or 'Ninguna'}
- Equipo disponible: {', '.join(request.available_equipment) if request.available_equipment else 'Estándar'}
- Notas: {request.additional_notes or 'Ninguna'}

Genera una rutina con {request.days_per_week} días. Para cada día incluye:
1. Nombre descriptivo del día
2. Lista de ejercicios con series, repeticiones y descanso
3. Duración estimada
4. Músculos enfocados

Usa ejercicios apropiados para {request.gym_type.value}.
Responde en formato JSON con esta estructura:
{{
  "routine_name": "Nombre de la rutina",
  "description": "Descripción breve",
  "days": [
    {{
      "day_name": "Día 1 - Pecho y Tríceps",
      "exercises": [
        {{
          "name": "Bench Press",
          "name_es": "Press de Banca",
          "sets": 4,
          "reps": 10,
          "rest_seconds": 90,
          "notes": "Controlar la bajada",
          "muscle_group": "CHEST",
          "equipment": "BARBELL"
        }}
      ],
      "estimated_duration_min": 60,
      "focus_muscles": ["Pecho", "Tríceps"]
    }}
  ],
  "weekly_schedule_suggestion": "Lun/Mie/Vie",
  "nutrition_tips": "Consejos nutricionales",
  "recovery_tips": "Consejos de recuperación"
}}"""
    
    try:
        # Llamar a OpenAI
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Eres un entrenador personal certificado experto en diseñar rutinas de entrenamiento personalizadas. Respondes siempre en JSON válido."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=2000
        )
        
        import json
        ai_response = json.loads(response.choices[0].message.content)
        
        return AIRoutineResponse(**ai_response)
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al generar rutina con IA: {str(e)}"
        )


@router.post("/chat", response_model=AIChatResponse)
async def chat_with_ai(
    request: AIChatRequest,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Chat con el asistente de IA (Premium)."""
    
    # Verificar que el usuario sea premium
    user = await verify_premium_user(user_id, db)
    
    # Construir el historial de conversación
    messages = [
        {
            "role": "system", 
            "content": """Eres un asistente virtual experto en fitness, nutrición y bienestar. 
Ayudas a los usuarios con:
- Consejos de entrenamiento y técnica de ejercicios
- Recomendaciones nutricionales y planes de alimentación
- Motivación y establecimiento de metas
- Recuperación y prevención de lesiones
- Dudas sobre rutinas y progresión

Responde de forma amigable, profesional y basada en evidencia científica.
Si se te pregunta sobre temas médicos serios, recomienda consultar a un profesional."""
        }
    ]
    
    # Agregar historial previo
    for msg in request.conversation_history:
        messages.append({"role": msg.role, "content": msg.content})
    
    # Agregar mensaje actual
    messages.append({"role": "user", "content": request.message})
    
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.8,
            max_tokens=500
        )
        
        ai_message = response.choices[0].message.content
        
        # Generar sugerencias relacionadas
        suggestions = []
        if request.context == "nutrition":
            suggestions = [
                "¿Qué alimentos debería comer pre-entrenamiento?",
                "Ayúdame a planificar mis comidas semanales",
                "¿Cuánta proteína necesito al día?"
            ]
        elif request.context == "training":
            suggestions = [
                "¿Cómo mejoro mi técnica en sentadillas?",
                "Genera una rutina de 4 días",
                "¿Cuánto descanso necesito entre series?"
            ]
        else:
            suggestions = [
                "Dame consejos para mantenerme motivado",
                "¿Cómo evito lesiones?",
                "Ayúdame a establecer metas realistas"
            ]
        
        return AIChatResponse(
            message=ai_message,
            suggestions=suggestions[:3]
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error en el chat con IA: {str(e)}"
        )


@router.post("/suggest-meals")
async def suggest_meals(
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Sugerir comidas basadas en las metas nutricionales del usuario (Premium)."""
    
    # Verificar que el usuario sea premium
    user = await verify_premium_user(user_id, db)
    
    from app.api.v1.endpoints.users import calculate_nutrition_goals
    
    try:
        # Obtener metas nutricionales del usuario
        goals = calculate_nutrition_goals(user)
        
        prompt = f"""Eres un nutricionista experto. Sugiere un plan de comidas para un día completo.

Metas nutricionales del usuario:
- Calorías objetivo: {goals['calorie_goal']} kcal
- Proteínas: {goals['protein_goal']}g
- Carbohidratos: {goals['carbs_goal']}g
- Grasas: {goals['fat_goal']}g

Genera un plan con:
- Desayuno
- Snack de media mañana
- Almuerzo
- Snack de tarde
- Cena

Para cada comida incluye:
1. Nombre del plato
2. Ingredientes con cantidades
3. Valores nutricionales aproximados
4. Tiempo de preparación

Responde en formato JSON."""
        
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Eres un nutricionista certificado. Creas planes de alimentación balanceados y deliciosos. Respondes en JSON válido."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1500
        )
        
        import json
        meal_plan = json.loads(response.choices[0].message.content)
        
        return meal_plan
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al generar sugerencias de comidas: {str(e)}"
        )
