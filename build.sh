#!/bin/bash
# Build script for SONAR project

set -e  # Exit on error

echo " SONAR Build Script"
echo "===================="

# Check if Docker is available
if command -v docker &> /dev/null; then
    echo " Docker found"
    DOCKER_AVAILABLE=true
else
    echo "️  Docker not found - skipping Docker build"
    DOCKER_AVAILABLE=false
fi

# Check if Rust is available
if command -v cargo &> /dev/null; then
    echo " Rust found"
    RUST_AVAILABLE=true
else
    echo "️  Rust not found - skipping Rust build"
    RUST_AVAILABLE=false
fi

# Check if Python is available
if command -v python3 &> /dev/null; then
    echo " Python found"
    PYTHON_AVAILABLE=true
else
    echo " Python not found - Python is required"
    exit 1
fi

echo ""
echo " Installing Python dependencies..."
pip install -r requirements.txt

if [ "$RUST_AVAILABLE" = true ]; then
    echo ""
    echo " Building Rust engine..."
    cd engine_rust
    cargo build --release
    cd ..
    echo " Rust engine built successfully"
fi

echo ""
echo " Installing SONAR in development mode..."
pip install -e .

if [ "$DOCKER_AVAILABLE" = true ]; then
    echo ""
    read -p "Build Docker image? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo " Building Docker image..."
        docker-compose build
        echo " Docker image built successfully"
    fi
fi

echo ""
echo " Running tests..."
pytest

echo ""
echo " Build complete!"
echo ""
echo "Next steps:"
echo "  - Run analysis: sonar analyze <file>"
echo "  - Docker: docker-compose run sonar analyze /evidence/<file>"
echo "  - Read QUICKSTART.md for more examples"
