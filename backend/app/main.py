"""
FitLife API - Backend Principal
================================
API para la aplicación de fitness multiplataforma.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.config import settings
from app.api.v1.router import api_router
from app.db.session import engine
from app.db.base import Base


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Eventos de inicio y cierre de la aplicación."""
    # Startup: Crear tablas si no existen (solo en desarrollo)
    if settings.DEBUG:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    yield
    # Shutdown: Limpiar recursos si es necesario
    await engine.dispose()


app = FastAPI(
    title="FitLife API",
    description="""
    🏋️ API para la aplicación de fitness FitLife.
    
    ## Funcionalidades:
    
    * **Usuarios** - Registro, login y gestión de perfiles
    * **Rutinas** - Crear, editar y gestionar rutinas de entrenamiento
    * **Ejercicios** - Catálogo de ejercicios con instrucciones
    * **Nutrición** - Registro de comidas y control calórico
    * **Dashboard** - Estadísticas y evolución del entrenamiento
    * **IA** - Asistente inteligente para crear rutinas personalizadas
    """,
    version="1.0.0",
    lifespan=lifespan,
)

# Configurar CORS para permitir peticiones del frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.get_allowed_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir rutas de la API
app.include_router(api_router, prefix="/api/v1")


@app.get("/", tags=["Root"])
async def root():
    """Endpoint raíz de la API."""
    return {
        "message": "🏋️ Bienvenido a FitLife API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """Verificar el estado de la API."""
    return {
        "status": "healthy",
        "service": "FitLife API",
        "version": "1.0.0"
    }
