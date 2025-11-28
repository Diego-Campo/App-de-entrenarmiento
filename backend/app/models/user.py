"""
Modelo de Usuario
=================
Gestión de usuarios y perfiles de la aplicación.
"""

from datetime import datetime
from typing import Optional, List
from sqlalchemy import String, Boolean, Float, Integer, DateTime, Text, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum

from app.db.base import Base


class Gender(str, enum.Enum):
    """Género del usuario."""
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"


class FitnessGoal(str, enum.Enum):
    """Objetivo de fitness del usuario."""
    LOSE_WEIGHT = "lose_weight"
    GAIN_MUSCLE = "gain_muscle"
    MAINTAIN = "maintain"
    IMPROVE_ENDURANCE = "improve_endurance"
    FLEXIBILITY = "flexibility"


class ActivityLevel(str, enum.Enum):
    """Nivel de actividad física."""
    SEDENTARY = "sedentary"
    LIGHTLY_ACTIVE = "lightly_active"
    MODERATELY_ACTIVE = "moderately_active"
    VERY_ACTIVE = "very_active"
    EXTRA_ACTIVE = "extra_active"


class User(Base):
    """Modelo de usuario."""
    
    __tablename__ = "users"
    
    # Identificación
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    
    # Información personal
    first_name: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    last_name: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    birth_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    gender: Mapped[Optional[Gender]] = mapped_column(SQLEnum(Gender), nullable=True)
    
    # Datos físicos
    height_cm: Mapped[Optional[float]] = mapped_column(Float, nullable=True)  # Altura en cm
    weight_kg: Mapped[Optional[float]] = mapped_column(Float, nullable=True)  # Peso en kg
    
    # Objetivos y preferencias
    fitness_goal: Mapped[Optional[FitnessGoal]] = mapped_column(SQLEnum(FitnessGoal), nullable=True)
    activity_level: Mapped[Optional[ActivityLevel]] = mapped_column(SQLEnum(ActivityLevel), nullable=True)
    daily_calorie_goal: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    
    # Preferencias de entrenamiento
    preferred_gym_type: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)  # commercial, neighborhood, home
    
    # Avatar y perfil
    avatar_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    bio: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Estado de la cuenta
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    is_premium: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_login: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    
    # Relaciones
    routines: Mapped[List["Routine"]] = relationship("Routine", back_populates="user", cascade="all, delete-orphan")
    workout_logs: Mapped[List["WorkoutLog"]] = relationship("WorkoutLog", back_populates="user", cascade="all, delete-orphan")
    meals: Mapped[List["Meal"]] = relationship("Meal", back_populates="user", cascade="all, delete-orphan")
    body_measurements: Mapped[List["BodyMeasurement"]] = relationship("BodyMeasurement", back_populates="user", cascade="all, delete-orphan")
    
    def __repr__(self) -> str:
        return f"<User(id={self.id}, username='{self.username}', email='{self.email}')>"
