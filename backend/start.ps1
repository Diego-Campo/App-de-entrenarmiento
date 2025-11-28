# Script de inicio rápido para el backend de FitLife
# Ejecutar con: .\start.ps1

Write-Host "🏋️  Iniciando FitLife Backend..." -ForegroundColor Cyan
Write-Host ""

# Verificar si existe el entorno virtual
if (-Not (Test-Path "venv")) {
    Write-Host "❌ No se encontró el entorno virtual." -ForegroundColor Red
    Write-Host "👉 Ejecuta primero: python -m venv venv" -ForegroundColor Yellow
    exit 1
}

# Activar entorno virtual
Write-Host "✅ Activando entorno virtual..." -ForegroundColor Green
.\venv\Scripts\Activate.ps1

# Verificar si existe .env
if (-Not (Test-Path ".env")) {
    Write-Host "⚠️  No se encontró archivo .env" -ForegroundColor Yellow
    Write-Host "👉 Creando .env desde .env.example..." -ForegroundColor Yellow
    Copy-Item ".env.example" ".env"
    Write-Host "✅ Archivo .env creado. Por favor configúralo antes de continuar." -ForegroundColor Green
    Write-Host ""
    Write-Host "Edita el archivo .env con tus credenciales de PostgreSQL" -ForegroundColor Cyan
    exit 0
}

# Verificar que las dependencias estén instaladas
Write-Host "✅ Verificando dependencias..." -ForegroundColor Green
try {
    python -c "import fastapi" 2>$null
    if ($LASTEXITCODE -ne 0) {
        throw "FastAPI no instalado"
    }
} catch {
    Write-Host "⚠️  Instalando dependencias..." -ForegroundColor Yellow
    pip install -r requirements.txt
}

Write-Host ""
Write-Host "🚀 Iniciando servidor FastAPI..." -ForegroundColor Cyan
Write-Host "📍 URL: http://localhost:8000" -ForegroundColor Green
Write-Host "📚 Docs: http://localhost:8000/docs" -ForegroundColor Green
Write-Host ""
Write-Host "Presiona Ctrl+C para detener el servidor" -ForegroundColor Yellow
Write-Host ""

# Iniciar servidor
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
