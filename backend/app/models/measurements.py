"""
Modelos de Mediciones Corporales
================================
Seguimiento de peso, medidas y progreso físico.
"""

from datetime import datetime, date
from typing import Optional
from sqlalchemy import String, Integer, Float, DateTime, Date, Text, ForeignKey, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class BodyMeasurement(Base):
    """Registro de mediciones corporales."""
    
    __tablename__ = "body_measurements"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    
    # Fecha de la medición
    measurement_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    
    # Peso
    weight_kg: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    body_fat_percentage: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    muscle_mass_kg: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    
    # Medidas en cm
    chest_cm: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    waist_cm: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    hips_cm: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    left_arm_cm: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    right_arm_cm: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    left_thigh_cm: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    right_thigh_cm: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    left_calf_cm: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    right_calf_cm: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    neck_cm: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    shoulders_cm: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    
    # Notas
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Metadata
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    
    # Relaciones
    user: Mapped["User"] = relationship("User", back_populates="body_measurements")
    
    def __repr__(self) -> str:
        return f"<BodyMeasurement(user_id={self.user_id}, date='{self.measurement_date}')>"


class ProgressPhoto(Base):
    """Fotos de progreso del usuario."""
    
    __tablename__ = "progress_photos"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    
    # Fecha y tipo
    photo_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    photo_type: Mapped[str] = mapped_column(String(20), nullable=False)  # front, side, back
    
    # URL de la imagen
    image_url: Mapped[str] = mapped_column(String(500), nullable=False)
    thumbnail_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    
    # Mediciones asociadas (opcional)
    weight_kg: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    
    # Notas
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Privacidad
    is_private: Mapped[bool] = mapped_column(Boolean, default=True)
    
    # Metadata
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    
    def __repr__(self) -> str:
        return f"<ProgressPhoto(user_id={self.user_id}, date='{self.photo_date}')>"


class PersonalRecord(Base):
    """Records personales en ejercicios."""
    
    __tablename__ = "personal_records"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    exercise_id: Mapped[int] = mapped_column(Integer, ForeignKey("exercises.id"), nullable=False, index=True)
    
    # Record
    record_date: Mapped[date] = mapped_column(Date, nullable=False)
    weight_kg: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    reps: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    duration_seconds: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    
    # Tipo de record
    record_type: Mapped[str] = mapped_column(String(20), nullable=False)  # max_weight, max_reps, max_duration
    
    # Notas
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Metadata
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    
    def __repr__(self) -> str:
        return f"<PersonalRecord(user_id={self.user_id}, exercise_id={self.exercise_id})>"
