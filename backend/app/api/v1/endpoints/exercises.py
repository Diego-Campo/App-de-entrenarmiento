"""
Endpoints de Ejercicios
=======================
Catálogo y gestión de ejercicios.
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_

from app.db.session import get_db
from app.core.security import get_current_user_id
from app.models.exercise import Exercise
from app.schemas.exercise import ExerciseResponse, ExerciseFilter

router = APIRouter()


@router.get("/", response_model=List[ExerciseResponse])
async def get_exercises(
    muscle_group: Optional[str] = None,
    exercise_type: Optional[str] = None,
    equipment: Optional[str] = None,
    difficulty: Optional[str] = None,
    gym_type: Optional[str] = None,
    search: Optional[str] = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    db: AsyncSession = Depends(get_db)
):
    """Obtener catálogo de ejercicios con filtros."""
    
    query = select(Exercise).where(Exercise.is_active == True)
    
    # Aplicar filtros
    if muscle_group:
        query = query.where(Exercise.muscle_group == muscle_group)
    
    if exercise_type:
        query = query.where(Exercise.exercise_type == exercise_type)
    
    if equipment:
        query = query.where(Exercise.equipment == equipment)
    
    if difficulty:
        query = query.where(Exercise.difficulty == difficulty)
    
    if gym_type:
        if gym_type == "commercial":
            query = query.where(Exercise.suitable_for_commercial == True)
        elif gym_type == "neighborhood":
            query = query.where(Exercise.suitable_for_neighborhood == True)
        elif gym_type == "home":
            query = query.where(Exercise.suitable_for_home == True)
    
    if search:
        search_pattern = f"%{search}%"
        query = query.where(
            or_(
                Exercise.name.ilike(search_pattern),
                Exercise.name_es.ilike(search_pattern)
            )
        )
    
    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    exercises = result.scalars().all()
    
    return exercises


@router.get("/{exercise_id}", response_model=ExerciseResponse)
async def get_exercise(
    exercise_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Obtener detalles de un ejercicio específico."""
    
    result = await db.execute(select(Exercise).where(Exercise.id == exercise_id))
    exercise = result.scalar_one_or_none()
    
    if not exercise:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ejercicio no encontrado"
        )
    
    return exercise
