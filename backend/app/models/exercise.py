"""
Modelos de Ejercicios y Rutinas
===============================
Gestión de ejercicios, rutinas y entrenamientos.
"""

from datetime import datetime
from typing import Optional, List
from sqlalchemy import String, Integer, Float, DateTime, Text, ForeignKey, Enum as SQLEnum, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum

from app.db.base import Base


class MuscleGroup(str, enum.Enum):
    """Grupos musculares."""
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


class ExerciseType(str, enum.Enum):
    """Tipo de ejercicio."""
    STRENGTH = "strength"
    CARDIO = "cardio"
    FLEXIBILITY = "flexibility"
    CALISTHENICS = "calisthenics"
    COMPOUND = "compound"
    ISOLATION = "isolation"


class EquipmentType(str, enum.Enum):
    """Tipo de equipamiento necesario."""
    NONE = "none"  # Sin equipamiento (calistenia)
    BARBELL = "barbell"
    DUMBBELL = "dumbbell"
    CABLE = "cable"
    MACHINE = "machine"
    KETTLEBELL = "kettlebell"
    RESISTANCE_BAND = "resistance_band"
    PULL_UP_BAR = "pull_up_bar"
    BENCH = "bench"
    CARDIO_MACHINE = "cardio_machine"


class GymType(str, enum.Enum):
    """Tipo de gimnasio."""
    COMMERCIAL = "commercial"  # Gym comercial completo
    NEIGHBORHOOD = "neighborhood"  # Gym de barrio (equipo básico)
    HOME = "home"  # Entrenamiento en casa


class DifficultyLevel(str, enum.Enum):
    """Nivel de dificultad."""
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


class Exercise(Base):
    """Catálogo de ejercicios."""
    
    __tablename__ = "exercises"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    name_es: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)  # Nombre en español
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    instructions: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Clasificación
    muscle_group: Mapped[MuscleGroup] = mapped_column(SQLEnum(MuscleGroup), nullable=False, index=True)
    secondary_muscles: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)  # CSV de músculos secundarios
    exercise_type: Mapped[ExerciseType] = mapped_column(SQLEnum(ExerciseType), nullable=False)
    equipment: Mapped[EquipmentType] = mapped_column(SQLEnum(EquipmentType), nullable=False)
    difficulty: Mapped[DifficultyLevel] = mapped_column(SQLEnum(DifficultyLevel), nullable=False)
    
    # Compatibilidad con tipos de gym
    suitable_for_commercial: Mapped[bool] = mapped_column(Boolean, default=True)
    suitable_for_neighborhood: Mapped[bool] = mapped_column(Boolean, default=True)
    suitable_for_home: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # Media
    video_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    image_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    gif_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    
    # Métricas estimadas
    calories_per_minute: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    
    # Metadata
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    
    def __repr__(self) -> str:
        return f"<Exercise(id={self.id}, name='{self.name}')>"


class Routine(Base):
    """Rutina de entrenamiento creada por el usuario."""
    
    __tablename__ = "routines"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Configuración
    gym_type: Mapped[GymType] = mapped_column(SQLEnum(GymType), nullable=False)
    difficulty: Mapped[DifficultyLevel] = mapped_column(SQLEnum(DifficultyLevel), nullable=False)
    estimated_duration_min: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    
    # Días de la semana (almacenado como CSV: "monday,wednesday,friday")
    scheduled_days: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    
    # Si fue generada por IA
    is_ai_generated: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # Estado
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    is_public: Mapped[bool] = mapped_column(Boolean, default=False)  # Para compartir rutinas
    
    # Timestamps
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relaciones
    user: Mapped["User"] = relationship("User", back_populates="routines")
    routine_exercises: Mapped[List["RoutineExercise"]] = relationship(
        "RoutineExercise", back_populates="routine", cascade="all, delete-orphan"
    )
    workout_logs: Mapped[List["WorkoutLog"]] = relationship("WorkoutLog", back_populates="routine")
    
    def __repr__(self) -> str:
        return f"<Routine(id={self.id}, name='{self.name}')>"


class RoutineExercise(Base):
    """Ejercicios dentro de una rutina con configuración específica."""
    
    __tablename__ = "routine_exercises"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    routine_id: Mapped[int] = mapped_column(Integer, ForeignKey("routines.id"), nullable=False, index=True)
    exercise_id: Mapped[int] = mapped_column(Integer, ForeignKey("exercises.id"), nullable=False)
    
    # Orden en la rutina
    order: Mapped[int] = mapped_column(Integer, nullable=False)
    
    # Día de la semana (opcional, para rutinas divididas por días)
    day_of_week: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    
    # Configuración del ejercicio
    sets: Mapped[int] = mapped_column(Integer, default=3)
    reps: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)  # Null si es por tiempo
    duration_seconds: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)  # Para ejercicios por tiempo
    rest_seconds: Mapped[int] = mapped_column(Integer, default=60)
    
    # Peso objetivo (opcional)
    target_weight_kg: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    
    # Notas
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Relaciones
    routine: Mapped["Routine"] = relationship("Routine", back_populates="routine_exercises")
    exercise: Mapped["Exercise"] = relationship("Exercise")
    
    def __repr__(self) -> str:
        return f"<RoutineExercise(routine_id={self.routine_id}, exercise_id={self.exercise_id})>"


class WorkoutLog(Base):
    """Registro de entrenamientos completados."""
    
    __tablename__ = "workout_logs"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    routine_id: Mapped[Optional[int]] = mapped_column(Integer, ForeignKey("routines.id"), nullable=True)
    
    # Información del entrenamiento
    started_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    finished_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    duration_minutes: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    
    # Métricas
    total_volume_kg: Mapped[Optional[float]] = mapped_column(Float, nullable=True)  # Peso total levantado
    calories_burned: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    
    # Valoración del usuario
    rating: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)  # 1-5
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    mood: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)  # great, good, normal, tired, exhausted
    
    # Metadata
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    
    # Relaciones
    user: Mapped["User"] = relationship("User", back_populates="workout_logs")
    routine: Mapped[Optional["Routine"]] = relationship("Routine", back_populates="workout_logs")
    exercise_logs: Mapped[List["ExerciseLog"]] = relationship("ExerciseLog", back_populates="workout_log", cascade="all, delete-orphan")
    
    def __repr__(self) -> str:
        return f"<WorkoutLog(id={self.id}, user_id={self.user_id})>"


class ExerciseLog(Base):
    """Registro detallado de cada ejercicio dentro de un entrenamiento."""
    
    __tablename__ = "exercise_logs"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    workout_log_id: Mapped[int] = mapped_column(Integer, ForeignKey("workout_logs.id"), nullable=False, index=True)
    exercise_id: Mapped[int] = mapped_column(Integer, ForeignKey("exercises.id"), nullable=False)
    
    # Orden en el entrenamiento
    order: Mapped[int] = mapped_column(Integer, nullable=False)
    
    # Datos de la serie (stored as JSON-like string: "10,10,8" for reps, "60,60,55" for weights)
    sets_completed: Mapped[int] = mapped_column(Integer, nullable=False)
    reps_per_set: Mapped[str] = mapped_column(String(100), nullable=False)  # "10,10,8,6"
    weight_per_set: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)  # "60,60,55,55"
    
    # Métricas
    total_volume: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    
    # Notas y records
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    is_personal_record: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # Relaciones
    workout_log: Mapped["WorkoutLog"] = relationship("WorkoutLog", back_populates="exercise_logs")
    exercise: Mapped["Exercise"] = relationship("Exercise")
    
    def __repr__(self) -> str:
        return f"<ExerciseLog(id={self.id}, exercise_id={self.exercise_id})>"
