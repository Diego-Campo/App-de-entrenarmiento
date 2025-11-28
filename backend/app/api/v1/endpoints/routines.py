"""
Endpoints de Rutinas
====================
Crear y gestionar rutinas de entrenamiento.
"""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.db.session import get_db
from app.core.security import get_current_user_id
from app.models.exercise import Routine, RoutineExercise, WorkoutLog, ExerciseLog
from app.schemas.exercise import (
    RoutineCreate,
    RoutineResponse,
    RoutineListResponse,
    RoutineUpdate,
    RoutineExerciseCreate,
    WorkoutLogCreate,
    WorkoutLogResponse
)

router = APIRouter()


@router.post("/", response_model=RoutineResponse, status_code=status.HTTP_201_CREATED)
async def create_routine(
    routine_data: RoutineCreate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Crear una nueva rutina."""
    
    # Crear rutina
    new_routine = Routine(
        user_id=user_id,
        name=routine_data.name,
        description=routine_data.description,
        gym_type=routine_data.gym_type,
        difficulty=routine_data.difficulty,
        estimated_duration_min=routine_data.estimated_duration_min,
        scheduled_days=routine_data.scheduled_days
    )
    
    db.add(new_routine)
    await db.flush()  # Para obtener el ID
    
    # Agregar ejercicios
    for exercise_data in routine_data.exercises:
        routine_exercise = RoutineExercise(
            routine_id=new_routine.id,
            exercise_id=exercise_data.exercise_id,
            order=exercise_data.order,
            sets=exercise_data.sets,
            reps=exercise_data.reps,
            duration_seconds=exercise_data.duration_seconds,
            rest_seconds=exercise_data.rest_seconds,
            target_weight_kg=exercise_data.target_weight_kg,
            notes=exercise_data.notes
        )
        db.add(routine_exercise)
    
    await db.commit()
    
    # Recargar con relaciones
    result = await db.execute(
        select(Routine)
        .where(Routine.id == new_routine.id)
        .options(
            selectinload(Routine.routine_exercises)
            .selectinload(RoutineExercise.exercise)
        )
    )
    routine = result.scalar_one()
    
    return routine


@router.get("/", response_model=List[RoutineListResponse])
async def get_my_routines(
    user_id: int = Depends(get_current_user_id),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db)
):
    """Obtener rutinas del usuario."""
    
    query = (
        select(Routine)
        .where(Routine.user_id == user_id)
        .options(
            selectinload(Routine.routine_exercises)
            .selectinload(RoutineExercise.exercise)
        )
        .order_by(Routine.created_at.desc())
        .offset(skip)
        .limit(limit)
    )
    
    result = await db.execute(query)
    routines = result.scalars().all()
    
    return routines


@router.get("/{routine_id}", response_model=RoutineResponse)
async def get_routine(
    routine_id: int,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Obtener detalles de una rutina."""
    
    result = await db.execute(
        select(Routine)
        .where(Routine.id == routine_id)
        .options(
            selectinload(Routine.routine_exercises)
            .selectinload(RoutineExercise.exercise)
        )
    )
    routine = result.scalar_one_or_none()
    
    if not routine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rutina no encontrada"
        )
    
    # Verificar que pertenece al usuario (o es pública)
    if routine.user_id != user_id and not routine.is_public:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tienes acceso a esta rutina"
        )
    
    return routine


@router.put("/{routine_id}", response_model=RoutineResponse)
async def update_routine(
    routine_id: int,
    routine_data: RoutineUpdate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Actualizar una rutina."""
    
    result = await db.execute(select(Routine).where(Routine.id == routine_id))
    routine = result.scalar_one_or_none()
    
    if not routine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rutina no encontrada"
        )
    
    if routine.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No puedes editar esta rutina"
        )
    
    # Actualizar campos
    update_data = routine_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(routine, field, value)
    
    await db.commit()
    await db.refresh(routine)
    
    # Cargar los ejercicios de la rutina
    result = await db.execute(
        select(Routine)
        .options(selectinload(Routine.routine_exercises))
        .where(Routine.id == routine_id)
    )
    routine = result.scalar_one()
    
    return routine


@router.delete("/{routine_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_routine(
    routine_id: int,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Eliminar una rutina."""
    
    result = await db.execute(select(Routine).where(Routine.id == routine_id))
    routine = result.scalar_one_or_none()
    
    if not routine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rutina no encontrada"
        )
    
    if routine.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No puedes eliminar esta rutina"
        )
    
    await db.delete(routine)
    await db.commit()
    
    return None


@router.post("/{routine_id}/exercises/", response_model=RoutineResponse, status_code=status.HTTP_201_CREATED)
async def add_exercise_to_routine(
    routine_id: int,
    exercise_data: RoutineExerciseCreate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Agregar ejercicio a una rutina."""
    
    # Verificar que la rutina existe y pertenece al usuario
    result = await db.execute(select(Routine).where(Routine.id == routine_id))
    routine = result.scalar_one_or_none()
    
    if not routine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rutina no encontrada"
        )
    
    if routine.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No puedes modificar esta rutina"
        )
    
    # Verificar que el ejercicio no esté duplicado
    existing = await db.execute(
        select(RoutineExercise).where(
            RoutineExercise.routine_id == routine_id,
            RoutineExercise.exercise_id == exercise_data.exercise_id
        )
    )
    if existing.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Este ejercicio ya está en la rutina"
        )
    
    # Crear el ejercicio en la rutina
    routine_exercise = RoutineExercise(
        routine_id=routine_id,
        exercise_id=exercise_data.exercise_id,
        order=exercise_data.order,
        day_of_week=exercise_data.day_of_week,
        sets=exercise_data.sets,
        reps=exercise_data.reps,
        duration_seconds=exercise_data.duration_seconds,
        rest_seconds=exercise_data.rest_seconds,
        target_weight_kg=exercise_data.target_weight_kg,
        notes=exercise_data.notes
    )
    
    db.add(routine_exercise)
    await db.commit()
    
    # Recargar rutina con ejercicios
    result = await db.execute(
        select(Routine)
        .where(Routine.id == routine_id)
        .options(
            selectinload(Routine.routine_exercises)
            .selectinload(RoutineExercise.exercise)
        )
    )
    routine = result.scalar_one()
    
    return routine


@router.delete("/{routine_id}/exercises/{routine_exercise_id}/", status_code=status.HTTP_204_NO_CONTENT)
async def remove_exercise_from_routine(
    routine_id: int,
    routine_exercise_id: int,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Eliminar un ejercicio de una rutina."""
    
    # Verificar que la rutina existe y pertenece al usuario
    result = await db.execute(select(Routine).where(Routine.id == routine_id))
    routine = result.scalar_one_or_none()
    
    if not routine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rutina no encontrada"
        )
    
    if routine.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No puedes modificar esta rutina"
        )
    
    # Buscar y eliminar el ejercicio
    result = await db.execute(
        select(RoutineExercise).where(
            RoutineExercise.id == routine_exercise_id,
            RoutineExercise.routine_id == routine_id
        )
    )
    routine_exercise = result.scalar_one_or_none()
    
    if not routine_exercise:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ejercicio no encontrado en la rutina"
        )
    
    await db.delete(routine_exercise)
    await db.commit()
    
    return None


@router.patch("/{routine_id}/exercises/reorder/", response_model=RoutineResponse)
async def reorder_routine_exercises(
    routine_id: int,
    exercise_orders: List[dict],  # [{"id": 1, "order": 1}, {"id": 2, "order": 2}]
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Reordenar ejercicios en una rutina."""
    
    # Verificar que la rutina existe y pertenece al usuario
    result = await db.execute(select(Routine).where(Routine.id == routine_id))
    routine = result.scalar_one_or_none()
    
    if not routine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rutina no encontrada"
        )
    
    if routine.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No puedes modificar esta rutina"
        )
    
    # Actualizar el orden de cada ejercicio
    for item in exercise_orders:
        result = await db.execute(
            select(RoutineExercise).where(
                RoutineExercise.id == item['id'],
                RoutineExercise.routine_id == routine_id
            )
        )
        routine_exercise = result.scalar_one_or_none()
        if routine_exercise:
            routine_exercise.order = item['order']
    
    await db.commit()
    
    # Recargar rutina con ejercicios ordenados
    result = await db.execute(
        select(Routine)
        .where(Routine.id == routine_id)
        .options(
            selectinload(Routine.routine_exercises)
            .selectinload(RoutineExercise.exercise)
        )
    )
    routine = result.scalar_one()
    
    return routine


@router.post("/workouts", response_model=WorkoutLogResponse, status_code=status.HTTP_201_CREATED)
async def log_workout(
    workout_data: WorkoutLogCreate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Registrar un entrenamiento completado."""
    
    # Calcular duración
    duration_minutes = None
    if workout_data.finished_at:
        duration = workout_data.finished_at - workout_data.started_at
        duration_minutes = int(duration.total_seconds() / 60)
    
    # Crear log de entrenamiento
    workout_log = WorkoutLog(
        user_id=user_id,
        routine_id=workout_data.routine_id,
        started_at=workout_data.started_at,
        finished_at=workout_data.finished_at,
        duration_minutes=duration_minutes,
        rating=workout_data.rating,
        notes=workout_data.notes,
        mood=workout_data.mood
    )
    
    db.add(workout_log)
    await db.flush()
    
    # Agregar logs de ejercicios
    total_volume = 0.0
    for exercise_data in workout_data.exercises:
        reps_list = [str(s.reps) for s in exercise_data.sets]
        weights_list = [str(s.weight_kg) if s.weight_kg else "0" for s in exercise_data.sets]
        
        # Calcular volumen del ejercicio
        exercise_volume = sum(
            s.reps * (s.weight_kg or 0) for s in exercise_data.sets
        )
        total_volume += exercise_volume
        
        exercise_log = ExerciseLog(
            workout_log_id=workout_log.id,
            exercise_id=exercise_data.exercise_id,
            order=exercise_data.order,
            sets_completed=len(exercise_data.sets),
            reps_per_set=",".join(reps_list),
            weight_per_set=",".join(weights_list),
            total_volume=exercise_volume,
            notes=exercise_data.notes,
            is_personal_record=False
        )
        db.add(exercise_log)
    
    workout_log.total_volume_kg = total_volume
    
    await db.commit()
    
    # Recargar con relaciones
    result = await db.execute(
        select(WorkoutLog)
        .where(WorkoutLog.id == workout_log.id)
        .options(
            selectinload(WorkoutLog.exercise_logs)
            .selectinload(ExerciseLog.exercise)
        )
    )
    workout_log = result.scalar_one()
    
    return workout_log


@router.get("/workouts/history", response_model=List[WorkoutLogResponse])
async def get_workout_history(
    user_id: int = Depends(get_current_user_id),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db)
):
    """Obtener historial de entrenamientos."""
    
    query = (
        select(WorkoutLog)
        .where(WorkoutLog.user_id == user_id)
        .order_by(WorkoutLog.started_at.desc())
        .offset(skip)
        .limit(limit)
        .options(selectinload(WorkoutLog.exercise_logs))
    )
    
    result = await db.execute(query)
    workouts = result.scalars().all()
    
    return workouts
