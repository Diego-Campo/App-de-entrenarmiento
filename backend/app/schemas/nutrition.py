"""
Schemas de Nutrición
====================
Validación de datos para comidas y seguimiento nutricional.
"""

from datetime import datetime, date
from typing import Optional, List
from pydantic import BaseModel, Field, ConfigDict
from enum import Enum


class MealType(str, Enum):
    BREAKFAST = "breakfast"
    MORNING_SNACK = "morning_snack"
    LUNCH = "lunch"
    AFTERNOON_SNACK = "afternoon_snack"
    DINNER = "dinner"
    NIGHT_SNACK = "night_snack"


# ==================== FOOD ====================

class FoodBase(BaseModel):
    """Base para alimentos."""
    name: str = Field(..., min_length=2, max_length=200)
    brand: Optional[str] = Field(None, max_length=100)
    barcode: Optional[str] = Field(None, max_length=50)
    calories: float = Field(..., ge=0)
    protein_g: float = Field(..., ge=0)
    carbs_g: float = Field(..., ge=0)
    fat_g: float = Field(..., ge=0)
    fiber_g: Optional[float] = Field(None, ge=0)
    sugar_g: Optional[float] = Field(None, ge=0)
    sodium_mg: Optional[float] = Field(None, ge=0)
    serving_size_g: Optional[float] = Field(None, ge=0)
    serving_description: Optional[str] = Field(None, max_length=100)
    category: Optional[str] = Field(None, max_length=50)


class FoodCreate(FoodBase):
    """Schema para crear alimento."""
    pass


class FoodResponse(FoodBase):
    """Schema de respuesta de alimento."""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    image_url: Optional[str] = None
    is_verified: bool


class FoodSearch(BaseModel):
    """Schema para buscar alimentos."""
    query: Optional[str] = None
    barcode: Optional[str] = None
    category: Optional[str] = None


# ==================== MEAL FOOD ====================

class MealFoodCreate(BaseModel):
    """Schema para agregar alimento a comida."""
    food_id: int
    quantity_g: float = Field(..., ge=0.1)
    servings: Optional[float] = None


class MealFoodResponse(BaseModel):
    """Schema de respuesta de alimento en comida."""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    food: FoodResponse
    quantity_g: float
    servings: Optional[float] = None
    calories: float
    protein_g: float
    carbs_g: float
    fat_g: float


# ==================== MEAL ====================

class MealBase(BaseModel):
    """Base para comida."""
    meal_type: MealType
    meal_date: date
    meal_time: Optional[datetime] = None
    name: Optional[str] = Field(None, max_length=100)
    notes: Optional[str] = None


class MealCreate(MealBase):
    """Schema para crear comida."""
    foods: List[MealFoodCreate] = []


class MealUpdate(BaseModel):
    """Schema para actualizar comida."""
    meal_type: Optional[MealType] = None
    meal_time: Optional[datetime] = None
    name: Optional[str] = Field(None, max_length=100)
    notes: Optional[str] = None


class MealResponse(MealBase):
    """Schema de respuesta de comida."""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    user_id: int
    total_calories: Optional[float] = None
    total_protein: Optional[float] = None
    total_carbs: Optional[float] = None
    total_fat: Optional[float] = None
    image_url: Optional[str] = None
    created_at: datetime
    meal_foods: List[MealFoodResponse] = []


class MealListResponse(MealBase):
    """Schema de respuesta de lista de comidas."""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    total_calories: Optional[float] = None
    total_protein: Optional[float] = None
    total_carbs: Optional[float] = None
    total_fat: Optional[float] = None
    meal_foods: List[MealFoodResponse] = []


# ==================== DAILY NUTRITION ====================

class DailyNutritionResponse(BaseModel):
    """Resumen nutricional diario."""
    model_config = ConfigDict(from_attributes=True)
    
    summary_date: date
    total_calories: float
    total_protein: float
    total_carbs: float
    total_fat: float
    total_fiber: Optional[float] = None
    calorie_goal: Optional[int] = None
    protein_goal: Optional[int] = None
    carbs_goal: Optional[int] = None
    fat_goal: Optional[int] = None
    water_ml: Optional[int] = None
    water_goal_ml: Optional[int] = None
    meals: List[MealListResponse] = []


class WaterIntakeUpdate(BaseModel):
    """Actualizar consumo de agua."""
    water_ml: Optional[int] = Field(None, ge=0, le=10000)
    water_goal_ml: Optional[int] = Field(None, ge=0, le=10000)


class NutritionGoalsUpdate(BaseModel):
    """Actualizar objetivos nutricionales."""
    calorie_goal: Optional[int] = Field(None, ge=500, le=10000)
    protein_goal: Optional[int] = Field(None, ge=0, le=500)
    carbs_goal: Optional[int] = Field(None, ge=0, le=1000)
    fat_goal: Optional[int] = Field(None, ge=0, le=500)
    water_goal_ml: Optional[int] = Field(None, ge=0, le=10000)
