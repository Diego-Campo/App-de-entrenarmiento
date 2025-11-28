"""
Modelos de Nutrición
====================
Gestión de comidas, alimentos y seguimiento nutricional.
"""

from datetime import datetime, date
from typing import Optional, List
from sqlalchemy import String, Integer, Float, DateTime, Date, Text, ForeignKey, Enum as SQLEnum, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum

from app.db.base import Base


class MealType(str, enum.Enum):
    """Tipo de comida."""
    BREAKFAST = "breakfast"
    MORNING_SNACK = "morning_snack"
    LUNCH = "lunch"
    AFTERNOON_SNACK = "afternoon_snack"
    DINNER = "dinner"
    NIGHT_SNACK = "night_snack"


class Food(Base):
    """Catálogo de alimentos con información nutricional."""
    
    __tablename__ = "foods"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    
    # Información básica
    name: Mapped[str] = mapped_column(String(200), nullable=False, index=True)
    brand: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    barcode: Mapped[Optional[str]] = mapped_column(String(50), nullable=True, unique=True, index=True)
    
    # Información nutricional por 100g
    calories: Mapped[float] = mapped_column(Float, nullable=False)
    protein_g: Mapped[float] = mapped_column(Float, nullable=False)
    carbs_g: Mapped[float] = mapped_column(Float, nullable=False)
    fat_g: Mapped[float] = mapped_column(Float, nullable=False)
    fiber_g: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    sugar_g: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    sodium_mg: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    
    # Tamaño de porción típica
    serving_size_g: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    serving_description: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)  # "1 taza", "2 unidades"
    
    # Categoría
    category: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)  # fruits, vegetables, proteins, etc.
    
    # Imagen
    image_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    
    # Metadata
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    created_by_user_id: Mapped[Optional[int]] = mapped_column(Integer, ForeignKey("users.id"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    
    def __repr__(self) -> str:
        return f"<Food(id={self.id}, name='{self.name}')>"


class Meal(Base):
    """Registro de comidas del usuario."""
    
    __tablename__ = "meals"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    
    # Información de la comida
    meal_type: Mapped[MealType] = mapped_column(SQLEnum(MealType), nullable=False)
    meal_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    meal_time: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    
    # Nombre opcional
    name: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Imagen de la comida
    image_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    
    # Totales calculados
    total_calories: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    total_protein: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    total_carbs: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    total_fat: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    
    # Metadata
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relaciones
    user: Mapped["User"] = relationship("User", back_populates="meals")
    meal_foods: Mapped[List["MealFood"]] = relationship("MealFood", back_populates="meal", cascade="all, delete-orphan")
    
    def __repr__(self) -> str:
        return f"<Meal(id={self.id}, type='{self.meal_type}', date='{self.meal_date}')>"


class MealFood(Base):
    """Alimentos dentro de una comida."""
    
    __tablename__ = "meal_foods"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    meal_id: Mapped[int] = mapped_column(Integer, ForeignKey("meals.id"), nullable=False, index=True)
    food_id: Mapped[int] = mapped_column(Integer, ForeignKey("foods.id"), nullable=False)
    
    # Cantidad consumida
    quantity_g: Mapped[float] = mapped_column(Float, nullable=False)
    servings: Mapped[Optional[float]] = mapped_column(Float, nullable=True)  # Número de porciones
    
    # Valores nutricionales calculados para esta cantidad
    calories: Mapped[float] = mapped_column(Float, nullable=False)
    protein_g: Mapped[float] = mapped_column(Float, nullable=False)
    carbs_g: Mapped[float] = mapped_column(Float, nullable=False)
    fat_g: Mapped[float] = mapped_column(Float, nullable=False)
    
    # Relaciones
    meal: Mapped["Meal"] = relationship("Meal", back_populates="meal_foods")
    food: Mapped["Food"] = relationship("Food")
    
    def __repr__(self) -> str:
        return f"<MealFood(meal_id={self.meal_id}, food_id={self.food_id})>"


class DailyNutritionSummary(Base):
    """Resumen nutricional diario."""
    
    __tablename__ = "daily_nutrition_summaries"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    summary_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    
    # Totales del día
    total_calories: Mapped[float] = mapped_column(Float, default=0)
    total_protein: Mapped[float] = mapped_column(Float, default=0)
    total_carbs: Mapped[float] = mapped_column(Float, default=0)
    total_fat: Mapped[float] = mapped_column(Float, default=0)
    total_fiber: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    
    # Objetivos del día
    calorie_goal: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    protein_goal: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    carbs_goal: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    fat_goal: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    
    # Hidratación
    water_ml: Mapped[Optional[int]] = mapped_column(Integer, nullable=True, default=0)
    water_goal_ml: Mapped[Optional[int]] = mapped_column(Integer, nullable=True, default=2000)
    
    # Metadata
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self) -> str:
        return f"<DailyNutritionSummary(user_id={self.user_id}, date='{self.summary_date}')>"
