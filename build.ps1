# Build script for SONAR project (Windows)

Write-Host " SONAR Build Script" -ForegroundColor Cyan
Write-Host "====================" -ForegroundColor Cyan
Write-Host ""

# Check if Docker is available
$dockerAvailable = $false
if (Get-Command docker -ErrorAction SilentlyContinue) {
    Write-Host " Docker found" -ForegroundColor Green
    $dockerAvailable = $true
} else {
    Write-Host "️  Docker not found - skipping Docker build" -ForegroundColor Yellow
}

# Check if Rust is available
$rustAvailable = $false
if (Get-Command cargo -ErrorAction SilentlyContinue) {
    Write-Host " Rust found" -ForegroundColor Green
    $rustAvailable = $true
} else {
    Write-Host "️  Rust not found - skipping Rust build" -ForegroundColor Yellow
}

# Check if Python is available
$pythonAvailable = $false
if (Get-Command python -ErrorAction SilentlyContinue) {
    Write-Host " Python found" -ForegroundColor Green
    $pythonAvailable = $true
} else {
    Write-Host " Python not found - Python is required" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host " Installing Python dependencies..." -ForegroundColor Cyan
pip install -r requirements.txt

if ($rustAvailable) {
    Write-Host ""
    Write-Host " Building Rust engine..." -ForegroundColor Cyan
    Push-Location engine_rust
    cargo build --release
    Pop-Location
    Write-Host " Rust engine built successfully" -ForegroundColor Green
}

Write-Host ""
Write-Host " Installing SONAR in development mode..." -ForegroundColor Cyan
pip install -e .

if ($dockerAvailable) {
    Write-Host ""
    $buildDocker = Read-Host "Build Docker image? (y/n)"
    if ($buildDocker -eq "y" -or $buildDocker -eq "Y") {
        Write-Host " Building Docker image..." -ForegroundColor Cyan
        docker-compose build
        Write-Host " Docker image built successfully" -ForegroundColor Green
    }
}

Write-Host ""
Write-Host " Running tests..." -ForegroundColor Cyan
pytest

Write-Host ""
Write-Host " Build complete!" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "  - Run analysis: sonar analyze <file>"
Write-Host "  - Docker: docker-compose run sonar analyze /evidence/<file>"
Write-Host "  - Read QUICKSTART.md for more examples"
