"""
Script para poblar la base de datos con alimentos comunes.
"""
import asyncio
import sys
from pathlib import Path

# Agregar el directorio raíz al path
sys.path.append(str(Path(__file__).parent))

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy import select

# Importar modelos
from app.db.base import Base
from app.models.nutrition import Food

# Conexión a la base de datos
DATABASE_URL = "postgresql+asyncpg://postgres:CampoVivero2025*@localhost:5432/fitness_app"
engine = create_async_engine(DATABASE_URL)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

# Alimentos comunes con información nutricional por 100g
COMMON_FOODS = [
    # Proteínas
    {"name": "Pechuga de pollo", "category": "proteinas", "calories": 165, "protein_g": 31, "carbs_g": 0, "fat_g": 3.6, "is_verified": True},
    {"name": "Carne de res magra", "category": "proteinas", "calories": 250, "protein_g": 26, "carbs_g": 0, "fat_g": 15, "is_verified": True},
    {"name": "Atún en agua", "category": "proteinas", "calories": 116, "protein_g": 26, "carbs_g": 0, "fat_g": 0.8, "is_verified": True},
    {"name": "Salmón", "category": "proteinas", "calories": 208, "protein_g": 20, "carbs_g": 0, "fat_g": 13, "is_verified": True},
    {"name": "Huevo entero", "category": "proteinas", "calories": 155, "protein_g": 13, "carbs_g": 1.1, "fat_g": 11, "is_verified": True},
    {"name": "Clara de huevo", "category": "proteinas", "calories": 52, "protein_g": 11, "carbs_g": 0.7, "fat_g": 0.2, "is_verified": True},
    
    # Carbohidratos
    {"name": "Arroz blanco cocido", "category": "carbohidratos", "calories": 130, "protein_g": 2.7, "carbs_g": 28, "fat_g": 0.3, "is_verified": True},
    {"name": "Arroz integral cocido", "category": "carbohidratos", "calories": 112, "protein_g": 2.6, "carbs_g": 24, "fat_g": 0.9, "is_verified": True},
    {"name": "Papa cocida", "category": "carbohidratos", "calories": 77, "protein_g": 2, "carbs_g": 17, "fat_g": 0.1, "is_verified": True},
    {"name": "Camote/Batata", "category": "carbohidratos", "calories": 86, "protein_g": 1.6, "carbs_g": 20, "fat_g": 0.1, "is_verified": True},
    {"name": "Avena", "category": "carbohidratos", "calories": 389, "protein_g": 17, "carbs_g": 66, "fat_g": 7, "fiber_g": 10, "is_verified": True},
    {"name": "Pan integral", "category": "carbohidratos", "calories": 247, "protein_g": 13, "carbs_g": 41, "fat_g": 3.4, "fiber_g": 7, "is_verified": True},
    {"name": "Pasta cocida", "category": "carbohidratos", "calories": 131, "protein_g": 5, "carbs_g": 25, "fat_g": 1.1, "is_verified": True},
    
    # Frutas
    {"name": "Plátano/Banana", "category": "frutas", "calories": 89, "protein_g": 1.1, "carbs_g": 23, "fat_g": 0.3, "fiber_g": 2.6, "sugar_g": 12, "is_verified": True},
    {"name": "Manzana", "category": "frutas", "calories": 52, "protein_g": 0.3, "carbs_g": 14, "fat_g": 0.2, "fiber_g": 2.4, "sugar_g": 10, "is_verified": True},
    {"name": "Naranja", "category": "frutas", "calories": 47, "protein_g": 0.9, "carbs_g": 12, "fat_g": 0.1, "fiber_g": 2.4, "sugar_g": 9, "is_verified": True},
    {"name": "Fresa", "category": "frutas", "calories": 32, "protein_g": 0.7, "carbs_g": 7.7, "fat_g": 0.3, "fiber_g": 2, "sugar_g": 4.9, "is_verified": True},
    {"name": "Uvas", "category": "frutas", "calories": 69, "protein_g": 0.7, "carbs_g": 18, "fat_g": 0.2, "fiber_g": 0.9, "sugar_g": 16, "is_verified": True},
    
    # Vegetales
    {"name": "Brócoli", "category": "vegetales", "calories": 34, "protein_g": 2.8, "carbs_g": 7, "fat_g": 0.4, "fiber_g": 2.6, "is_verified": True},
    {"name": "Espinaca", "category": "vegetales", "calories": 23, "protein_g": 2.9, "carbs_g": 3.6, "fat_g": 0.4, "fiber_g": 2.2, "is_verified": True},
    {"name": "Tomate", "category": "vegetales", "calories": 18, "protein_g": 0.9, "carbs_g": 3.9, "fat_g": 0.2, "fiber_g": 1.2, "is_verified": True},
    {"name": "Lechuga", "category": "vegetales", "calories": 15, "protein_g": 1.4, "carbs_g": 2.9, "fat_g": 0.2, "fiber_g": 1.3, "is_verified": True},
    {"name": "Zanahoria", "category": "vegetales", "calories": 41, "protein_g": 0.9, "carbs_g": 10, "fat_g": 0.2, "fiber_g": 2.8, "is_verified": True},
    
    # Grasas saludables
    {"name": "Aguacate", "category": "grasas", "calories": 160, "protein_g": 2, "carbs_g": 9, "fat_g": 15, "fiber_g": 7, "is_verified": True},
    {"name": "Almendras", "category": "grasas", "calories": 579, "protein_g": 21, "carbs_g": 22, "fat_g": 50, "fiber_g": 12, "is_verified": True},
    {"name": "Nueces", "category": "grasas", "calories": 654, "protein_g": 15, "carbs_g": 14, "fat_g": 65, "fiber_g": 7, "is_verified": True},
    {"name": "Aceite de oliva", "category": "grasas", "calories": 884, "protein_g": 0, "carbs_g": 0, "fat_g": 100, "is_verified": True},
    {"name": "Mantequilla de maní", "category": "grasas", "calories": 588, "protein_g": 25, "carbs_g": 20, "fat_g": 50, "fiber_g": 6, "is_verified": True},
    
    # Lácteos
    {"name": "Leche descremada", "category": "lacteos", "calories": 34, "protein_g": 3.4, "carbs_g": 5, "fat_g": 0.1, "is_verified": True},
    {"name": "Leche entera", "category": "lacteos", "calories": 61, "protein_g": 3.2, "carbs_g": 4.8, "fat_g": 3.3, "is_verified": True},
    {"name": "Yogur griego natural", "category": "lacteos", "calories": 59, "protein_g": 10, "carbs_g": 3.6, "fat_g": 0.4, "is_verified": True},
    {"name": "Queso cottage", "category": "lacteos", "calories": 98, "protein_g": 11, "carbs_g": 3.4, "fat_g": 4.3, "is_verified": True},
    {"name": "Queso cheddar", "category": "lacteos", "calories": 403, "protein_g": 25, "carbs_g": 1.3, "fat_g": 33, "is_verified": True},
    
    # Legumbres
    {"name": "Frijoles negros cocidos", "category": "legumbres", "calories": 132, "protein_g": 8.9, "carbs_g": 24, "fat_g": 0.5, "fiber_g": 8.7, "is_verified": True},
    {"name": "Lentejas cocidas", "category": "legumbres", "calories": 116, "protein_g": 9, "carbs_g": 20, "fat_g": 0.4, "fiber_g": 7.9, "is_verified": True},
    {"name": "Garbanzos cocidos", "category": "legumbres", "calories": 164, "protein_g": 8.9, "carbs_g": 27, "fat_g": 2.6, "fiber_g": 7.6, "is_verified": True},
]

async def seed_foods():
    """Poblar la base de datos con alimentos comunes."""
    async with AsyncSessionLocal() as db:
        try:
            # Verificar si ya existen alimentos
            result = await db.execute(select(Food).limit(1))
            existing = result.scalar_one_or_none()
            
            if existing:
                print("⚠️  Ya existen alimentos en la base de datos. Abortando...")
                return
            
            # Crear alimentos
            print("📦 Creando alimentos...")
            for food_data in COMMON_FOODS:
                food = Food(**food_data)
                db.add(food)
            
            await db.commit()
            print(f"✓ {len(COMMON_FOODS)} alimentos creados exitosamente")
            
        except Exception as e:
            print(f"❌ Error: {e}")
            await db.rollback()

if __name__ == "__main__":
    asyncio.run(seed_foods())
