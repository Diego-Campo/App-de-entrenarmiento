"""
Endpoints de Mediciones
=======================
Seguimiento de medidas corporales y progreso.
"""

from typing import List
from datetime import date
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import get_db
from app.core.security import get_current_user_id
from app.models.measurements import BodyMeasurement, ProgressPhoto
from app.schemas.measurements import (
    BodyMeasurementCreate,
    BodyMeasurementResponse,
    ProgressPhotoCreate,
    ProgressPhotoResponse
)

router = APIRouter()


@router.post("/body", response_model=BodyMeasurementResponse, status_code=status.HTTP_201_CREATED)
async def create_measurement(
    measurement_data: BodyMeasurementCreate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Registrar mediciones corporales."""
    
    measurement = BodyMeasurement(
        user_id=user_id,
        **measurement_data.model_dump()
    )
    
    db.add(measurement)
    await db.commit()
    await db.refresh(measurement)
    
    return measurement


@router.get("/body", response_model=List[BodyMeasurementResponse])
async def get_measurements(
    user_id: int = Depends(get_current_user_id),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    db: AsyncSession = Depends(get_db)
):
    """Obtener historial de mediciones."""
    
    query = (
        select(BodyMeasurement)
        .where(BodyMeasurement.user_id == user_id)
        .order_by(BodyMeasurement.measurement_date.desc())
        .offset(skip)
        .limit(limit)
    )
    
    result = await db.execute(query)
    measurements = result.scalars().all()
    
    return measurements


@router.post("/photos", response_model=ProgressPhotoResponse, status_code=status.HTTP_201_CREATED)
async def upload_progress_photo(
    photo_data: ProgressPhotoCreate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Subir foto de progreso."""
    
    photo = ProgressPhoto(
        user_id=user_id,
        **photo_data.model_dump()
    )
    
    db.add(photo)
    await db.commit()
    await db.refresh(photo)
    
    return photo


@router.get("/photos", response_model=List[ProgressPhotoResponse])
async def get_progress_photos(
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """Obtener fotos de progreso."""
    
    query = (
        select(ProgressPhoto)
        .where(ProgressPhoto.user_id == user_id)
        .order_by(ProgressPhoto.photo_date.desc())
    )
    
    result = await db.execute(query)
    photos = result.scalars().all()
    
    return photos
