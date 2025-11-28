"""
Endpoints de Dashboard
======================
Estadísticas y resumen del progreso del usuario.
"""

from datetime import datetime, timedelta, date, timezone
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.db.session import get_db
from app.core.security import get_current_user_id
from app.models.exercise import WorkoutLog, ExerciseLog
from app.models.nutrition import DailyNutritionSummary
from app.models.measurements import BodyMeasurement
from app.schemas.measurements import DashboardStatsResponse

router = APIRouter()


@router.get("/stats", response_model=DashboardStatsResponse)
async def get_dashboard_stats(
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Obtener estadísticas para el dashboard."""
    
    today = date.today()
    week_ago = today - timedelta(days=7)
    month_ago = today - timedelta(days=30)
    
    # Entrenamientos esta semana
    result = await db.execute(
        select(func.count(WorkoutLog.id))
        .where(
            WorkoutLog.user_id == user_id,
            WorkoutLog.started_at >= week_ago
        )
    )
    workouts_this_week = result.scalar() or 0
    
    # Entrenamientos este mes
    result = await db.execute(
        select(func.count(WorkoutLog.id))
        .where(
            WorkoutLog.user_id == user_id,
            WorkoutLog.started_at >= month_ago
        )
    )
    workouts_this_month = result.scalar() or 0
    
    # Total entrenamientos
    result = await db.execute(
        select(func.count(WorkoutLog.id))
        .where(WorkoutLog.user_id == user_id)
    )
    total_workouts = result.scalar() or 0
    
    # Peso actual
    result = await db.execute(
        select(BodyMeasurement)
        .where(BodyMeasurement.user_id == user_id)
        .order_by(BodyMeasurement.measurement_date.desc())
        .limit(1)
    )
    latest_measurement = result.scalar_one_or_none()
    current_weight = latest_measurement.weight_kg if latest_measurement else None
    
    # Cambio de peso en 30 días
    weight_change_30d = None
    if current_weight:
        result = await db.execute(
            select(BodyMeasurement)
            .where(
                BodyMeasurement.user_id == user_id,
                BodyMeasurement.measurement_date >= month_ago
            )
            .order_by(BodyMeasurement.measurement_date)
            .limit(1)
        )
        old_measurement = result.scalar_one_or_none()
        if old_measurement and old_measurement.weight_kg:
            weight_change_30d = current_weight - old_measurement.weight_kg
    
    # Promedio de calorías últimos 7 días
    result = await db.execute(
        select(func.avg(DailyNutritionSummary.total_calories))
        .where(
            DailyNutritionSummary.user_id == user_id,
            DailyNutritionSummary.summary_date >= week_ago
        )
    )
    avg_calories = result.scalar()
    
    # Tiempo total de entrenamiento esta semana
    result = await db.execute(
        select(func.sum(WorkoutLog.duration_minutes))
        .where(
            WorkoutLog.user_id == user_id,
            WorkoutLog.started_at >= week_ago
        )
    )
    total_minutes = result.scalar() or 0
    
    # Promedio de duración
    result = await db.execute(
        select(func.avg(WorkoutLog.duration_minutes))
        .where(WorkoutLog.user_id == user_id)
    )
    avg_duration = result.scalar()
    
    # Agua consumida hoy
    result = await db.execute(
        select(DailyNutritionSummary)
        .where(
            DailyNutritionSummary.user_id == user_id,
            DailyNutritionSummary.summary_date == today
        )
    )
    today_nutrition = result.scalar_one_or_none()
    water_ml_today = today_nutrition.water_ml if today_nutrition else 0
    water_goal_ml = today_nutrition.water_goal_ml if today_nutrition else 2000
    calories_today = today_nutrition.total_calories if today_nutrition else 0
    calorie_goal = today_nutrition.calorie_goal if today_nutrition else None
    
    # Calcular adherencia a calorías (últimos 7 días)
    calorie_adherence = None
    if calorie_goal and avg_calories:
        calorie_adherence = min(100, (avg_calories / calorie_goal) * 100)
    
    # Calcular racha de entrenamientos
    # Contar días consecutivos con workout desde hoy hacia atrás
    current_streak = 0
    check_date = datetime.now(timezone.utc).date()
    for _ in range(365):  # Max 1 año de racha
        workout_count = await db.execute(
            select(func.count(WorkoutLog.id))
            .where(
                WorkoutLog.user_id == user_id,
                func.date(WorkoutLog.started_at) == check_date
            )
        )
        count = workout_count.scalar() or 0
        if count > 0:
            current_streak += 1
            check_date -= timedelta(days=1)
        else:
            break
    
    # Contar récords personales del mes actual (asumiendo campo is_personal_record en ExerciseLog)
    # Por ahora retornamos 0 ya que no tenemos ese campo implementado
    new_records_this_month = 0
    
    return {
        "workouts_this_week": workouts_this_week,
        "workouts_this_month": workouts_this_month,
        "total_workouts": total_workouts,
        "current_streak": current_streak,
        "current_weight": current_weight,
        "weight_change_30d": weight_change_30d,
        "avg_daily_calories_7d": avg_calories,
        "calories_today": calories_today,
        "water_ml_today": water_ml_today,
        "water_goal_ml": water_goal_ml,
        "calorie_goal_adherence_7d": calorie_adherence,
        "new_records_this_month": new_records_this_month,
        "total_workout_minutes_week": int(total_minutes),
        "avg_workout_duration": int(avg_duration) if avg_duration else None
    }
