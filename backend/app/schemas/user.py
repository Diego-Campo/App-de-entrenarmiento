"""
Schemas de Usuario
==================
Validación de datos para usuarios y autenticación.
"""

from datetime import datetime, date
from typing import Optional
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from enum import Enum


class Gender(str, Enum):
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"


class FitnessGoal(str, Enum):
    LOSE_WEIGHT = "lose_weight"
    GAIN_MUSCLE = "gain_muscle"
    MAINTAIN = "maintain"
    IMPROVE_ENDURANCE = "improve_endurance"
    FLEXIBILITY = "flexibility"


class ActivityLevel(str, Enum):
    SEDENTARY = "sedentary"
    LIGHTLY_ACTIVE = "lightly_active"
    MODERATELY_ACTIVE = "moderately_active"
    VERY_ACTIVE = "very_active"
    EXTRA_ACTIVE = "extra_active"


# ==================== AUTH ====================

class UserCreate(BaseModel):
    """Schema para crear un nuevo usuario."""
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=8, max_length=100)
    first_name: Optional[str] = Field(None, max_length=100)
    last_name: Optional[str] = Field(None, max_length=100)


class UserLogin(BaseModel):
    """Schema para login."""
    email: EmailStr
    password: str


class Token(BaseModel):
    """Schema para respuesta de token."""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class TokenRefresh(BaseModel):
    """Schema para refrescar token."""
    refresh_token: str


# ==================== USER PROFILE ====================

class UserProfileUpdate(BaseModel):
    """Schema para actualizar perfil de usuario."""
    first_name: Optional[str] = Field(None, max_length=100)
    last_name: Optional[str] = Field(None, max_length=100)
    birth_date: Optional[date] = None
    gender: Optional[Gender] = None
    height_cm: Optional[float] = Field(None, ge=50, le=300)
    weight_kg: Optional[float] = Field(None, ge=20, le=500)
    fitness_goal: Optional[FitnessGoal] = None
    activity_level: Optional[ActivityLevel] = None
    daily_calorie_goal: Optional[int] = Field(None, ge=500, le=10000)
    preferred_gym_type: Optional[str] = Field(None, pattern="^(commercial|neighborhood|home)$")
    bio: Optional[str] = Field(None, max_length=500)


class UserResponse(BaseModel):
    """Schema para respuesta de usuario."""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    email: str
    username: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    birth_date: Optional[date] = None
    gender: Optional[Gender] = None
    height_cm: Optional[float] = None
    weight_kg: Optional[float] = None
    fitness_goal: Optional[FitnessGoal] = None
    activity_level: Optional[ActivityLevel] = None
    daily_calorie_goal: Optional[int] = None
    preferred_gym_type: Optional[str] = None
    avatar_url: Optional[str] = None
    bio: Optional[str] = None
    is_premium: bool = False
    created_at: datetime


class UserStats(BaseModel):
    """Estadísticas del usuario."""
    total_workouts: int
    total_workout_time_minutes: int
    current_streak_days: int
    longest_streak_days: int
    total_weight_lifted_kg: float
    favorite_exercise: Optional[str] = None
    member_since: datetime


class NutritionGoalsResponse(BaseModel):
    """Objetivos nutricionales calculados."""
    calorie_goal: int
    protein_goal: int
    carbs_goal: int
    fat_goal: int
    water_goal_ml: int
    bmr: int  # Tasa Metabólica Basal
    tdee: int  # Total Daily Energy Expenditure
