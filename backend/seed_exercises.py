"""
Script para poblar la base de datos con ejercicios de ejemplo
"""
import asyncio
from sqlalchemy import select
from app.db.session import AsyncSessionLocal
from app.models.exercise import Exercise

# Ejercicios de ejemplo
SAMPLE_EXERCISES = [
    # PECHO
    {
        "name": "Bench Press",
        "name_es": "Press de Banca",
        "description": "Ejercicio compuesto para pecho, hombros y tríceps",
        "muscle_group": "chest",
        "exercise_type": "strength",
        "equipment": "barbell",
        "difficulty": "intermediate",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": False,
    },
    {
        "name": "Push-ups",
        "name_es": "Flexiones",
        "description": "Ejercicio de peso corporal para pecho y tríceps",
        "muscle_group": "chest",
        "exercise_type": "strength",
        "equipment": "none",
        "difficulty": "beginner",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": True,
    },
    {
        "name": "Dumbbell Flyes",
        "name_es": "Aperturas con Mancuernas",
        "description": "Ejercicio de aislamiento para pecho",
        "muscle_group": "chest",
        "exercise_type": "strength",
        "equipment": "dumbbell",
        "difficulty": "intermediate",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": True,
    },
    # ESPALDA
    {
        "name": "Pull-ups",
        "name_es": "Dominadas",
        "description": "Ejercicio compuesto para espalda y bíceps",
        "muscle_group": "back",
        "exercise_type": "strength",
        "equipment": "pull_up_bar",
        "difficulty": "intermediate",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": True,
    },
    {
        "name": "Barbell Row",
        "name_es": "Remo con Barra",
        "description": "Ejercicio compuesto para espalda",
        "muscle_group": "back",
        "exercise_type": "strength",
        "equipment": "barbell",
        "difficulty": "intermediate",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": False,
    },
    {
        "name": "Lat Pulldown",
        "name_es": "Jalón al Pecho",
        "description": "Ejercicio para dorsales",
        "muscle_group": "back",
        "exercise_type": "strength",
        "equipment": "machine",
        "difficulty": "beginner",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": False,
    },
    # PIERNAS
    {
        "name": "Squats",
        "name_es": "Sentadillas",
        "description": "Ejercicio compuesto para piernas",
        "muscle_group": "quadriceps",
        "exercise_type": "strength",
        "equipment": "barbell",
        "difficulty": "intermediate",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": False,
    },
    {
        "name": "Bodyweight Squats",
        "name_es": "Sentadillas sin Peso",
        "description": "Sentadillas con peso corporal",
        "muscle_group": "quadriceps",
        "exercise_type": "strength",
        "equipment": "none",
        "difficulty": "beginner",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": True,
    },
    {
        "name": "Leg Press",
        "name_es": "Prensa de Piernas",
        "description": "Ejercicio de máquina para cuádriceps",
        "muscle_group": "quadriceps",
        "exercise_type": "strength",
        "equipment": "machine",
        "difficulty": "beginner",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": False,
    },
    {
        "name": "Deadlift",
        "name_es": "Peso Muerto",
        "description": "Ejercicio compuesto para cuerpo completo",
        "muscle_group": "back",
        "exercise_type": "strength",
        "equipment": "barbell",
        "difficulty": "advanced",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": False,
    },
    # HOMBROS
    {
        "name": "Shoulder Press",
        "name_es": "Press Militar",
        "description": "Ejercicio para hombros",
        "muscle_group": "shoulders",
        "exercise_type": "strength",
        "equipment": "barbell",
        "difficulty": "intermediate",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": False,
    },
    {
        "name": "Lateral Raises",
        "name_es": "Elevaciones Laterales",
        "description": "Ejercicio de aislamiento para hombros",
        "muscle_group": "shoulders",
        "exercise_type": "strength",
        "equipment": "dumbbell",
        "difficulty": "beginner",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": True,
    },
    # BRAZOS
    {
        "name": "Barbell Curl",
        "name_es": "Curl con Barra",
        "description": "Ejercicio para bíceps",
        "muscle_group": "biceps",
        "exercise_type": "strength",
        "equipment": "barbell",
        "difficulty": "beginner",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": True,
    },
    {
        "name": "Triceps Dips",
        "name_es": "Fondos de Tríceps",
        "description": "Ejercicio para tríceps",
        "muscle_group": "triceps",
        "exercise_type": "strength",
        "equipment": "none",
        "difficulty": "intermediate",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": True,
    },
    {
        "name": "Hammer Curls",
        "name_es": "Curl Martillo",
        "description": "Ejercicio para bíceps y antebrazos",
        "muscle_group": "biceps",
        "exercise_type": "strength",
        "equipment": "dumbbell",
        "difficulty": "beginner",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": True,
    },
    # CORE
    {
        "name": "Plank",
        "name_es": "Plancha",
        "description": "Ejercicio isométrico para core",
        "muscle_group": "abs",
        "exercise_type": "strength",
        "equipment": "none",
        "difficulty": "beginner",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": True,
    },
    {
        "name": "Crunches",
        "name_es": "Abdominales",
        "description": "Ejercicio básico para abdominales",
        "muscle_group": "abs",
        "exercise_type": "strength",
        "equipment": "none",
        "difficulty": "beginner",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": True,
    },
    # CARDIO
    {
        "name": "Running",
        "name_es": "Correr",
        "description": "Ejercicio cardiovascular",
        "muscle_group": "cardio",
        "exercise_type": "cardio",
        "equipment": "none",
        "difficulty": "beginner",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": True,
    },
    {
        "name": "Jump Rope",
        "name_es": "Saltar la Cuerda",
        "description": "Ejercicio cardiovascular de alta intensidad",
        "muscle_group": "cardio",
        "exercise_type": "cardio",
        "equipment": "resistance_band",
        "difficulty": "beginner",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": True,
    },
    {
        "name": "Burpees",
        "name_es": "Burpees",
        "description": "Ejercicio de cuerpo completo de alta intensidad",
        "muscle_group": "full_body",
        "exercise_type": "cardio",
        "equipment": "none",
        "difficulty": "intermediate",
        "suitable_for_commercial": True,
        "suitable_for_neighborhood": True,
        "suitable_for_home": True,
    },
]


async def seed_exercises():
    """Poblar la base de datos con ejercicios de ejemplo."""
    async with AsyncSessionLocal() as db:
        # Verificar si ya hay ejercicios
        result = await db.execute(select(Exercise))
        existing = result.scalars().all()
        
        if existing:
            print(f"Ya hay {len(existing)} ejercicios en la base de datos.")
            response = input("¿Desea agregar más ejercicios? (s/n): ")
            if response.lower() != 's':
                return
        
        # Crear ejercicios
        created_count = 0
        for exercise_data in SAMPLE_EXERCISES:
            # Verificar si ya existe
            result = await db.execute(
                select(Exercise).where(Exercise.name == exercise_data["name"])
            )
            if result.scalar_one_or_none():
                print(f"❌ {exercise_data['name']} ya existe, saltando...")
                continue
            
            exercise = Exercise(**exercise_data)
            db.add(exercise)
            created_count += 1
            print(f"✅ Creado: {exercise_data['name_es']} ({exercise_data['name']})")
        
        await db.commit()
        print(f"\n✅ Se crearon {created_count} ejercicios nuevos.")
        print(f"📊 Total de ejercicios en la base de datos: {len(existing) + created_count}")


if __name__ == "__main__":
    print("🏋️ Poblando base de datos con ejercicios de ejemplo...\n")
    asyncio.run(seed_exercises())
    print("\n✅ Proceso completado!")
