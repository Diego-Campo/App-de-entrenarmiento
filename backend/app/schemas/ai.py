"""
Schemas para IA
===============
Validación de datos para el asistente de IA.
"""

from typing import Optional, List
from pydantic import BaseModel, Field
from enum import Enum


class GymType(str, Enum):
    COMMERCIAL = "commercial"
    NEIGHBORHOOD = "neighborhood"
    HOME = "home"


class FitnessGoal(str, Enum):
    LOSE_WEIGHT = "lose_weight"
    GAIN_MUSCLE = "gain_muscle"
    MAINTAIN = "maintain"
    IMPROVE_ENDURANCE = "improve_endurance"
    FLEXIBILITY = "flexibility"


class DifficultyLevel(str, Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


class AIRoutineRequest(BaseModel):
    """Solicitud para generar rutina con IA."""
    gym_type: GymType
    fitness_goal: FitnessGoal
    difficulty: DifficultyLevel
    days_per_week: int = Field(..., ge=1, le=7)
    session_duration_minutes: int = Field(..., ge=15, le=180)
    focus_areas: Optional[List[str]] = None  # ["chest", "back", "legs"]
    injuries_or_limitations: Optional[str] = None
    available_equipment: Optional[List[str]] = None
    additional_notes: Optional[str] = None


class AIExerciseSuggestion(BaseModel):
    """Sugerencia de ejercicio de la IA."""
    name: str
    name_es: str
    sets: int
    reps: Optional[int] = None
    duration_seconds: Optional[int] = None
    rest_seconds: int
    notes: Optional[str] = None
    muscle_group: str
    equipment: str


class AIDayRoutine(BaseModel):
    """Rutina de un día generada por IA."""
    day_name: str  # "Día 1 - Pecho y Tríceps"
    exercises: List[AIExerciseSuggestion]
    estimated_duration_min: int
    focus_muscles: List[str]


class AIRoutineResponse(BaseModel):
    """Respuesta de rutina generada por IA."""
    routine_name: str
    description: str
    difficulty: DifficultyLevel
    gym_type: GymType
    days: List[AIDayRoutine]
    weekly_schedule_suggestion: str
    nutrition_tips: Optional[str] = None
    recovery_tips: Optional[str] = None


class AIChatMessage(BaseModel):
    """Mensaje de chat con la IA."""
    role: str = Field(..., pattern="^(user|assistant)$")
    content: str


class AIChatRequest(BaseModel):
    """Solicitud de chat con la IA."""
    message: str
    conversation_history: List[AIChatMessage] = []
    context: Optional[str] = None  # "nutrition", "training", "motivation"


class AIChatResponse(BaseModel):
    """Respuesta de chat de la IA."""
    message: str
    suggestions: Optional[List[str]] = None
