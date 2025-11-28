"""
Schemas de Ejercicios y Rutinas
===============================
Validación de datos para ejercicios, rutinas y entrenamientos.
"""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field, ConfigDict
from enum import Enum


class MuscleGroup(str, Enum):
    CHEST = "chest"
    BACK = "back"
    SHOULDERS = "shoulders"
    BICEPS = "biceps"
    TRICEPS = "triceps"
    FOREARMS = "forearms"
    ABS = "abs"
    OBLIQUES = "obliques"
    QUADRICEPS = "quadriceps"
    HAMSTRINGS = "hamstrings"
    GLUTES = "glutes"
    CALVES = "calves"
    FULL_BODY = "full_body"
    CARDIO = "cardio"


class ExerciseType(str, Enum):
    STRENGTH = "strength"
    CARDIO = "cardio"
    FLEXIBILITY = "flexibility"
    CALISTHENICS = "calisthenics"
    COMPOUND = "compound"
    ISOLATION = "isolation"


class EquipmentType(str, Enum):
    NONE = "none"
    BARBELL = "barbell"
    DUMBBELL = "dumbbell"
    CABLE = "cable"
    MACHINE = "machine"
    KETTLEBELL = "kettlebell"
    RESISTANCE_BAND = "resistance_band"
    PULL_UP_BAR = "pull_up_bar"
    BENCH = "bench"
    CARDIO_MACHINE = "cardio_machine"


class GymType(str, Enum):
    COMMERCIAL = "commercial"
    NEIGHBORHOOD = "neighborhood"
    HOME = "home"


class DifficultyLevel(str, Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


# ==================== EXERCISE ====================

class ExerciseBase(BaseModel):
    """Base para ejercicios."""
    name: str = Field(..., min_length=2, max_length=100)
    name_es: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = None
    instructions: Optional[str] = None
    muscle_group: MuscleGroup
    secondary_muscles: Optional[str] = None
    exercise_type: ExerciseType
    equipment: EquipmentType
    difficulty: DifficultyLevel


class ExerciseCreate(ExerciseBase):
    """Schema para crear ejercicio."""
    suitable_for_commercial: bool = True
    suitable_for_neighborhood: bool = True
    suitable_for_home: bool = False
    video_url: Optional[str] = None
    image_url: Optional[str] = None


class ExerciseResponse(ExerciseBase):
    """Schema de respuesta de ejercicio."""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    suitable_for_commercial: bool
    suitable_for_neighborhood: bool
    suitable_for_home: bool
    video_url: Optional[str] = None
    image_url: Optional[str] = None
    gif_url: Optional[str] = None
    calories_per_minute: Optional[float] = None


class ExerciseFilter(BaseModel):
    """Filtros para buscar ejercicios."""
    muscle_group: Optional[MuscleGroup] = None
    exercise_type: Optional[ExerciseType] = None
    equipment: Optional[EquipmentType] = None
    difficulty: Optional[DifficultyLevel] = None
    gym_type: Optional[GymType] = None
    search: Optional[str] = None


# ==================== ROUTINE EXERCISE ====================

class RoutineExerciseBase(BaseModel):
    """Base para ejercicio en rutina."""
    exercise_id: int
    order: int = Field(..., ge=1)
    day_of_week: Optional[str] = Field(None, pattern="^(monday|tuesday|wednesday|thursday|friday|saturday|sunday)$")
    sets: int = Field(3, ge=1, le=20)
    reps: Optional[int] = Field(None, ge=1, le=100)
    duration_seconds: Optional[int] = Field(None, ge=1)
    rest_seconds: int = Field(60, ge=0, le=600)
    target_weight_kg: Optional[float] = Field(None, ge=0)
    notes: Optional[str] = None


class RoutineExerciseCreate(RoutineExerciseBase):
    """Schema para agregar ejercicio a rutina."""
    pass


class RoutineExerciseResponse(RoutineExerciseBase):
    """Schema de respuesta de ejercicio en rutina."""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    exercise: ExerciseResponse


# ==================== ROUTINE ====================

class RoutineBase(BaseModel):
    """Base para rutina."""
    name: str = Field(..., min_length=2, max_length=100)
    description: Optional[str] = None
    gym_type: GymType
    difficulty: DifficultyLevel
    estimated_duration_min: Optional[int] = Field(None, ge=5, le=300)
    scheduled_days: Optional[str] = None


class RoutineCreate(RoutineBase):
    """Schema para crear rutina."""
    exercises: List[RoutineExerciseCreate] = []


class RoutineUpdate(BaseModel):
    """Schema para actualizar rutina."""
    name: Optional[str] = Field(None, min_length=2, max_length=100)
    description: Optional[str] = None
    gym_type: Optional[GymType] = None
    difficulty: Optional[DifficultyLevel] = None
    estimated_duration_min: Optional[int] = Field(None, ge=5, le=300)
    scheduled_days: Optional[str] = None
    is_active: Optional[bool] = None
    is_public: Optional[bool] = None


class RoutineResponse(RoutineBase):
    """Schema de respuesta de rutina."""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    user_id: int
    is_ai_generated: bool
    is_active: bool
    is_public: bool
    created_at: datetime
    updated_at: datetime
    routine_exercises: List[RoutineExerciseResponse] = []


class RoutineListResponse(RoutineBase):
    """Schema de respuesta de lista de rutinas."""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    user_id: int
    is_ai_generated: bool
    is_active: bool
    is_public: bool
    created_at: datetime
    routine_exercises: List[RoutineExerciseResponse] = []


# ==================== WORKOUT LOG ====================

class ExerciseSetLog(BaseModel):
    """Log de una serie de ejercicio."""
    reps: int = Field(..., ge=0)
    weight_kg: Optional[float] = Field(None, ge=0)


class ExerciseLogCreate(BaseModel):
    """Schema para registrar ejercicio en entrenamiento."""
    exercise_id: int
    order: int
    sets: List[ExerciseSetLog]
    notes: Optional[str] = None


class WorkoutLogCreate(BaseModel):
    """Schema para crear registro de entrenamiento."""
    routine_id: Optional[int] = None
    started_at: datetime
    finished_at: Optional[datetime] = None
    exercises: List[ExerciseLogCreate] = []
    rating: Optional[int] = Field(None, ge=1, le=5)
    notes: Optional[str] = None
    mood: Optional[str] = Field(None, pattern="^(great|good|normal|tired|exhausted)$")


class ExerciseLogResponse(BaseModel):
    """Schema de respuesta de ejercicio registrado."""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    exercise_id: int
    order: int
    sets_completed: int
    reps_per_set: str
    weight_per_set: Optional[str] = None
    total_volume: Optional[float] = None
    is_personal_record: bool


class WorkoutLogResponse(BaseModel):
    """Schema de respuesta de entrenamiento."""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    user_id: int
    routine_id: Optional[int] = None
    started_at: datetime
    finished_at: Optional[datetime] = None
    duration_minutes: Optional[int] = None
    total_volume_kg: Optional[float] = None
    calories_burned: Optional[int] = None
    rating: Optional[int] = None
    notes: Optional[str] = None
    mood: Optional[str] = None
    created_at: datetime
    exercise_logs: List[ExerciseLogResponse] = []
