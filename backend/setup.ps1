# Script de configuración inicial del backend
# Ejecutar con: .\setup.ps1

Write-Host "🏋️  Configuración Inicial de FitLife Backend" -ForegroundColor Cyan
Write-Host "=============================================" -ForegroundColor Cyan
Write-Host ""

# 1. Crear entorno virtual
Write-Host "1️⃣  Creando entorno virtual..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "   ⚠️  El entorno virtual ya existe. Saltando..." -ForegroundColor Yellow
} else {
    python -m venv venv
    Write-Host "   ✅ Entorno virtual creado" -ForegroundColor Green
}

Write-Host ""

# 2. Activar entorno virtual
Write-Host "2️⃣  Activando entorno virtual..." -ForegroundColor Yellow
.\venv\Scripts\Activate.ps1
Write-Host "   ✅ Entorno virtual activado" -ForegroundColor Green

Write-Host ""

# 3. Actualizar pip
Write-Host "3️⃣  Actualizando pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip --quiet
Write-Host "   ✅ pip actualizado" -ForegroundColor Green

Write-Host ""

# 4. Instalar dependencias
Write-Host "4️⃣  Instalando dependencias..." -ForegroundColor Yellow
Write-Host "   (Esto puede tomar unos minutos)" -ForegroundColor Gray
pip install -r requirements.txt --quiet
Write-Host "   ✅ Dependencias instaladas" -ForegroundColor Green

Write-Host ""

# 5. Crear archivo .env
Write-Host "5️⃣  Configurando variables de entorno..." -ForegroundColor Yellow
if (Test-Path ".env") {
    Write-Host "   ⚠️  El archivo .env ya existe. Saltando..." -ForegroundColor Yellow
} else {
    Copy-Item ".env.example" ".env"
    Write-Host "   ✅ Archivo .env creado" -ForegroundColor Green
}

Write-Host ""
Write-Host "=============================================" -ForegroundColor Cyan
Write-Host "✨ ¡Configuración completada!" -ForegroundColor Green
Write-Host ""
Write-Host "📝 Próximos pasos:" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Edita el archivo .env con tus credenciales:" -ForegroundColor White
Write-Host "   - DATABASE_URL (PostgreSQL)" -ForegroundColor Gray
Write-Host "   - SECRET_KEY (genera una clave segura)" -ForegroundColor Gray
Write-Host "   - OPENAI_API_KEY (opcional)" -ForegroundColor Gray
Write-Host ""
Write-Host "2. Crea la base de datos en PostgreSQL:" -ForegroundColor White
Write-Host "   createdb fitness_app" -ForegroundColor Gray
Write-Host ""
Write-Host "3. Inicia el servidor:" -ForegroundColor White
Write-Host "   .\start.ps1" -ForegroundColor Gray
Write-Host ""
Write-Host "=============================================" -ForegroundColor Cyan
