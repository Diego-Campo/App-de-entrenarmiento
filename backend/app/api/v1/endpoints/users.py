"""
Endpoints de Usuarios
=====================
Gestión de perfiles de usuario.
"""

from datetime import datetime, date
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import get_db
from app.core.security import get_current_user_id
from app.models.user import User, Gender, FitnessGoal, ActivityLevel
from app.schemas.user import UserResponse, UserProfileUpdate, NutritionGoalsResponse

router = APIRouter()


def calculate_age(birth_date: datetime) -> int:
    """Calcular edad a partir de fecha de nacimiento."""
    today = date.today()
    return today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))


def calculate_bmr(weight_kg: float, height_cm: float, age: int, gender: Gender) -> float:
    """Calcular BMR usando la ecuación de Mifflin-St Jeor."""
    if gender == Gender.MALE:
        return 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    else:  # FEMALE o OTHER
        return 10 * weight_kg + 6.25 * height_cm - 5 * age - 161


def get_activity_multiplier(activity_level: ActivityLevel) -> float:
    """Obtener multiplicador de actividad."""
    multipliers = {
        ActivityLevel.SEDENTARY: 1.2,
        ActivityLevel.LIGHTLY_ACTIVE: 1.375,
        ActivityLevel.MODERATELY_ACTIVE: 1.55,
        ActivityLevel.VERY_ACTIVE: 1.725,
        ActivityLevel.EXTRA_ACTIVE: 1.9,
    }
    return multipliers.get(activity_level, 1.2)


def calculate_nutrition_goals(user: User) -> dict:
    """Calcular objetivos nutricionales basados en datos del usuario."""
    
    if not all([user.weight_kg, user.height_cm, user.birth_date, user.gender, user.activity_level, user.fitness_goal]):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Faltan datos del perfil para calcular objetivos. Completa: peso, altura, fecha de nacimiento, género, nivel de actividad y objetivo fitness."
        )
    
    # Calcular edad
    age = calculate_age(user.birth_date)
    
    # Calcular BMR (Tasa Metabólica Basal)
    bmr = calculate_bmr(user.weight_kg, user.height_cm, age, user.gender)
    
    # Calcular TDEE (Total Daily Energy Expenditure)
    activity_multiplier = get_activity_multiplier(user.activity_level)
    tdee = bmr * activity_multiplier
    
    # Ajustar calorías según objetivo
    if user.fitness_goal == FitnessGoal.LOSE_WEIGHT:
        calories = tdee - 500  # Déficit de 500 kcal
        protein_ratio = 0.30  # 30% proteína
        carbs_ratio = 0.35    # 35% carbohidratos
        fat_ratio = 0.35      # 35% grasa
    elif user.fitness_goal == FitnessGoal.GAIN_MUSCLE:
        calories = tdee + 300  # Superávit de 300 kcal
        protein_ratio = 0.30  # 30% proteína
        carbs_ratio = 0.45    # 45% carbohidratos
        fat_ratio = 0.25      # 25% grasa
    else:  # MAINTAIN, IMPROVE_ENDURANCE, FLEXIBILITY
        calories = tdee
        protein_ratio = 0.25  # 25% proteína
        carbs_ratio = 0.45    # 45% carbohidratos
        fat_ratio = 0.30      # 30% grasa
    
    # Calcular macros en gramos
    protein_g = int((calories * protein_ratio) / 4)  # 4 kcal por gramo de proteína
    carbs_g = int((calories * carbs_ratio) / 4)      # 4 kcal por gramo de carbohidrato
    fat_g = int((calories * fat_ratio) / 9)          # 9 kcal por gramo de grasa
    
    # Agua recomendada (35ml por kg de peso)
    water_ml = int(user.weight_kg * 35)
    
    return {
        "calorie_goal": int(calories),
        "protein_goal": protein_g,
        "carbs_goal": carbs_g,
        "fat_goal": fat_g,
        "water_goal_ml": water_ml,
        "bmr": int(bmr),
        "tdee": int(tdee),
    }


@router.get("/me", response_model=UserResponse)
async def get_current_user(
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Obtener información del usuario actual."""
    
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    
    return user


@router.put("/me", response_model=UserResponse)
async def update_profile(
    profile_data: UserProfileUpdate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Actualizar perfil del usuario."""
    
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    
    # Actualizar campos proporcionados
    update_data = profile_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(user, field, value)
    
    await db.commit()
    await db.refresh(user)
    
    return user


@router.delete("/me", status_code=status.HTTP_204_NO_CONTENT)
async def delete_account(
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Eliminar cuenta de usuario."""
    
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    
    await db.delete(user)
    await db.commit()
    
    return None


@router.get("/me/nutrition-goals", response_model=NutritionGoalsResponse)
async def get_nutrition_goals(
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Calcular y obtener objetivos nutricionales personalizados."""
    
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    
    goals = calculate_nutrition_goals(user)
    
    return goals
