"""
Endpoints de Nutrición
======================
Gestión de comidas y seguimiento nutricional.
"""

from typing import List, Optional
from datetime import date
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.orm import selectinload

from app.db.session import get_db
from app.core.security import get_current_user_id
from app.models.nutrition import Food, Meal, MealFood, DailyNutritionSummary
from app.models.user import User
from app.schemas.nutrition import (
    FoodCreate,
    FoodResponse,
    MealCreate,
    MealResponse,
    DailyNutritionResponse,
    WaterIntakeUpdate
)
from app.api.v1.endpoints.users import calculate_nutrition_goals

router = APIRouter()


# ==================== FOODS ====================

@router.post("/foods", response_model=FoodResponse, status_code=status.HTTP_201_CREATED)
async def create_food(
    food_data: FoodCreate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Crear un nuevo alimento."""
    
    food = Food(
        **food_data.model_dump(),
        created_by_user_id=user_id
    )
    
    db.add(food)
    await db.commit()
    await db.refresh(food)
    
    return food


@router.get("/foods", response_model=List[FoodResponse])
async def search_foods(
    search: str = Query(None, min_length=2),
    barcode: Optional[str] = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    db: AsyncSession = Depends(get_db)
):
    """Buscar alimentos."""
    
    query = select(Food)
    
    if barcode:
        query = query.where(Food.barcode == barcode)
    elif search:
        search_pattern = f"%{search}%"
        query = query.where(Food.name.ilike(search_pattern))
    
    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    foods = result.scalars().all()
    
    return foods


# ==================== MEALS ====================

@router.post("/meals", response_model=MealResponse, status_code=status.HTTP_201_CREATED)
async def create_meal(
    meal_data: MealCreate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Registrar una comida."""
    
    # Crear comida
    meal = Meal(
        user_id=user_id,
        meal_type=meal_data.meal_type,
        meal_date=meal_data.meal_date,
        meal_time=meal_data.meal_time,
        name=meal_data.name,
        notes=meal_data.notes
    )
    
    db.add(meal)
    await db.flush()
    
    # Agregar alimentos y calcular totales
    total_calories = 0.0
    total_protein = 0.0
    total_carbs = 0.0
    total_fat = 0.0
    
    for food_data in meal_data.foods:
        # Obtener alimento
        result = await db.execute(select(Food).where(Food.id == food_data.food_id))
        food = result.scalar_one_or_none()
        
        if not food:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Alimento {food_data.food_id} no encontrado"
            )
        
        # Calcular valores nutricionales para la cantidad
        factor = food_data.quantity_g / 100  # Los valores están por 100g
        calories = food.calories * factor
        protein = food.protein_g * factor
        carbs = food.carbs_g * factor
        fat = food.fat_g * factor
        
        # Crear MealFood
        meal_food = MealFood(
            meal_id=meal.id,
            food_id=food.id,
            quantity_g=food_data.quantity_g,
            servings=food_data.servings,
            calories=calories,
            protein_g=protein,
            carbs_g=carbs,
            fat_g=fat
        )
        db.add(meal_food)
        
        # Acumular totales
        total_calories += calories
        total_protein += protein
        total_carbs += carbs
        total_fat += fat
    
    # Actualizar totales de la comida
    meal.total_calories = total_calories
    meal.total_protein = total_protein
    meal.total_carbs = total_carbs
    meal.total_fat = total_fat
    
    await db.commit()
    
    # Recargar con relaciones
    result = await db.execute(
        select(Meal)
        .where(Meal.id == meal.id)
        .options(
            selectinload(Meal.meal_foods)
            .selectinload(MealFood.food)
        )
    )
    meal = result.scalar_one()
    
    return meal


@router.get("/meals/daily/{meal_date}", response_model=DailyNutritionResponse)
async def get_daily_nutrition(
    meal_date: date,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Obtener resumen nutricional del día."""
    
    # Obtener usuario para calcular metas
    user_result = await db.execute(select(User).where(User.id == user_id))
    user = user_result.scalar_one()
    
    # Calcular metas nutricionales personalizadas
    try:
        goals = calculate_nutrition_goals(user)
    except HTTPException:
        # Si no tiene datos completos, usar valores por defecto
        goals = {
            "calorie_goal": 2000,
            "protein_goal": 150,
            "carbs_goal": 250,
            "fat_goal": 65,
            "water_goal_ml": 2000,
        }
    
    # Obtener comidas del día con sus alimentos
    result = await db.execute(
        select(Meal)
        .where(Meal.user_id == user_id, Meal.meal_date == meal_date)
        .options(
            selectinload(Meal.meal_foods)
            .selectinload(MealFood.food)
        )
        .order_by(Meal.meal_time)
    )
    meals = result.scalars().all()
    
    # Calcular totales
    total_calories = sum(m.total_calories or 0 for m in meals)
    total_protein = sum(m.total_protein or 0 for m in meals)
    total_carbs = sum(m.total_carbs or 0 for m in meals)
    total_fat = sum(m.total_fat or 0 for m in meals)
    
    # Obtener o crear resumen diario
    result = await db.execute(
        select(DailyNutritionSummary)
        .where(
            DailyNutritionSummary.user_id == user_id,
            DailyNutritionSummary.summary_date == meal_date
        )
    )
    summary = result.scalar_one_or_none()
    
    if not summary:
        summary = DailyNutritionSummary(
            user_id=user_id,
            summary_date=meal_date,
            water_ml=0,
            water_goal_ml=goals.get("water_goal_ml", 2000)
        )
        db.add(summary)
    
    # Actualizar totales
    summary.total_calories = total_calories
    summary.total_protein = total_protein
    summary.total_carbs = total_carbs
    summary.total_fat = total_fat
    
    await db.commit()
    
    return {
        "summary_date": meal_date,
        "total_calories": total_calories,
        "total_protein": total_protein,
        "total_carbs": total_carbs,
        "total_fat": total_fat,
        "calorie_goal": goals.get("calorie_goal"),
        "protein_goal": goals.get("protein_goal"),
        "carbs_goal": goals.get("carbs_goal"),
        "fat_goal": goals.get("fat_goal"),
        "water_ml": summary.water_ml,
        "water_goal_ml": goals.get("water_goal_ml", summary.water_goal_ml),
        "meals": meals
    }


@router.put("/water/{meal_date}")
async def update_water_intake(
    meal_date: date,
    water_data: WaterIntakeUpdate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Actualizar consumo de agua del día."""
    
    result = await db.execute(
        select(DailyNutritionSummary)
        .where(
            DailyNutritionSummary.user_id == user_id,
            DailyNutritionSummary.summary_date == meal_date
        )
    )
    summary = result.scalar_one_or_none()
    
    if not summary:
        summary = DailyNutritionSummary(
            user_id=user_id,
            summary_date=meal_date,
            water_goal_ml=2000  # Default
        )
        db.add(summary)
    
    if water_data.water_ml is not None:
        summary.water_ml = water_data.water_ml
    
    if water_data.water_goal_ml is not None:
        summary.water_goal_ml = water_data.water_goal_ml
    
    await db.commit()
    
    return {
        "message": "Datos de agua actualizados",
        "water_ml": summary.water_ml,
        "water_goal_ml": summary.water_goal_ml
    }
