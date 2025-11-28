"""
Configuración de la aplicación
==============================
Maneja todas las variables de entorno y configuraciones.
"""

from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    """Configuraciones de la aplicación."""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        env_file_encoding='utf-8'
    )
    
    # Información de la app
    APP_NAME: str = "FitLife API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # Base de datos
    DATABASE_URL: str = "postgresql+asyncpg://usuario:contraseña@localhost:5432/fitness_app"
    
    # Seguridad
    SECRET_KEY: str = "tu-clave-secreta-cambiar-en-produccion"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # OpenAI
    OPENAI_API_KEY: str = ""
    
    # CORS - se parseará desde string separado por comas
    ALLOWED_ORIGINS: str = "http://localhost:3000,http://localhost:8080"
    
    def get_allowed_origins(self) -> List[str]:
        """Obtener lista de orígenes permitidos."""
        return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",")]


@lru_cache()
def get_settings() -> Settings:
    """Obtener configuración cacheada."""
    return Settings()


settings = get_settings()
