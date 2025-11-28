"""
Schemas de Mediciones
=====================
Validación de datos para mediciones corporales y progreso.
"""

from datetime import date
from typing import Optional, List
from pydantic import BaseModel, Field, ConfigDict


# ==================== BODY MEASUREMENTS ====================

class BodyMeasurementBase(BaseModel):
    """Base para mediciones corporales."""
    measurement_date: date
    weight_kg: Optional[float] = Field(None, ge=20, le=500)
    body_fat_percentage: Optional[float] = Field(None, ge=1, le=70)
    muscle_mass_kg: Optional[float] = Field(None, ge=10, le=200)
    chest_cm: Optional[float] = Field(None, ge=30, le=200)
    waist_cm: Optional[float] = Field(None, ge=30, le=200)
    hips_cm: Optional[float] = Field(None, ge=30, le=200)
    left_arm_cm: Optional[float] = Field(None, ge=10, le=100)
    right_arm_cm: Optional[float] = Field(None, ge=10, le=100)
    left_thigh_cm: Optional[float] = Field(None, ge=20, le=150)
    right_thigh_cm: Optional[float] = Field(None, ge=20, le=150)
    left_calf_cm: Optional[float] = Field(None, ge=10, le=80)
    right_calf_cm: Optional[float] = Field(None, ge=10, le=80)
    neck_cm: Optional[float] = Field(None, ge=20, le=80)
    shoulders_cm: Optional[float] = Field(None, ge=50, le=200)
    notes: Optional[str] = None


class BodyMeasurementCreate(BodyMeasurementBase):
    """Schema para crear medición corporal."""
    pass


class BodyMeasurementResponse(BodyMeasurementBase):
    """Schema de respuesta de medición corporal."""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    user_id: int


# ==================== PROGRESS PHOTO ====================

class ProgressPhotoCreate(BaseModel):
    """Schema para crear foto de progreso."""
    photo_date: date
    photo_type: str = Field(..., pattern="^(front|side|back)$")
    image_url: str
    weight_kg: Optional[float] = Field(None, ge=20, le=500)
    notes: Optional[str] = None
    is_private: bool = True


class ProgressPhotoResponse(BaseModel):
    """Schema de respuesta de foto de progreso."""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    user_id: int
    photo_date: date
    photo_type: str
    image_url: str
    thumbnail_url: Optional[str] = None
    weight_kg: Optional[float] = None
    notes: Optional[str] = None


# ==================== PERSONAL RECORD ====================

class PersonalRecordResponse(BaseModel):
    """Schema de respuesta de record personal."""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    user_id: int
    exercise_id: int
    record_date: date
    weight_kg: Optional[float] = None
    reps: Optional[int] = None
    duration_seconds: Optional[int] = None
    record_type: str


# ==================== PROGRESS STATS ====================

class WeightProgressResponse(BaseModel):
    """Progreso de peso en el tiempo."""
    dates: List[date]
    weights: List[float]
    starting_weight: float
    current_weight: float
    weight_change: float
    goal_weight: Optional[float] = None


class MeasurementProgressResponse(BaseModel):
    """Progreso de medidas en el tiempo."""
    dates: List[date]
    measurement_name: str
    values: List[float]
    change: float


class DashboardStatsResponse(BaseModel):
    """Estadísticas para el dashboard."""
    # Entrenamientos
    workouts_this_week: int
    workouts_this_month: int
    total_workouts: int
    current_streak: int
    
    # Peso
    current_weight: Optional[float] = None
    weight_change_30d: Optional[float] = None
    
    # Nutrición
    avg_daily_calories_7d: Optional[float] = None
    calories_today: Optional[float] = None
    water_ml_today: int
    water_goal_ml: int
    calorie_goal_adherence_7d: Optional[float] = None  # Porcentaje
    
    # Records
    new_records_this_month: int
    
    # Tiempo de entrenamiento
    total_workout_minutes_week: int
    avg_workout_duration: Optional[int] = None
