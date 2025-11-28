"""
Router Principal de la API v1
=============================
Agrupa todas las rutas de la API.
"""

from fastapi import APIRouter

from app.api.v1.endpoints import auth, users, exercises, routines, nutrition, measurements, ai, dashboard

api_router = APIRouter()

# Autenticación
api_router.include_router(
    auth.router,
    prefix="/auth",
    tags=["Autenticación"]
)

# Usuarios
api_router.include_router(
    users.router,
    prefix="/users",
    tags=["Usuarios"]
)

# Ejercicios
api_router.include_router(
    exercises.router,
    prefix="/exercises",
    tags=["Ejercicios"]
)

# Rutinas
api_router.include_router(
    routines.router,
    prefix="/routines",
    tags=["Rutinas"]
)

# Nutrición
api_router.include_router(
    nutrition.router,
    prefix="/nutrition",
    tags=["Nutrición"]
)

# Mediciones
api_router.include_router(
    measurements.router,
    prefix="/measurements",
    tags=["Mediciones"]
)

# IA
api_router.include_router(
    ai.router,
    prefix="/ai",
    tags=["Asistente IA"]
)

# Dashboard
api_router.include_router(
    dashboard.router,
    prefix="/dashboard",
    tags=["Dashboard"]
)
