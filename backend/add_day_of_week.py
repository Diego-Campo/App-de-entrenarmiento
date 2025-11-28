from sqlalchemy import create_engine, text

engine = create_engine('postgresql+psycopg2://postgres:CampoVivero2025*@localhost:5432/fitness_app')

with engine.connect() as conn:
    conn.execute(text('ALTER TABLE routine_exercises ADD COLUMN IF NOT EXISTS day_of_week VARCHAR(20)'))
    conn.commit()
    print('✓ Columna day_of_week agregada exitosamente')
