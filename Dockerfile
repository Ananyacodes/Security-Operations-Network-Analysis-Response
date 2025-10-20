# SONAR - Digital Forensics Toolkit
# Multi-stage Docker build for optimized image size

# Stage 1: Rust builder
FROM rust:1.75-slim as rust-builder

WORKDIR /build

# Install build dependencies
RUN apt-get update && apt-get install -y \
    pkg-config \
    libssl-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy Rust engine source
COPY engine_rust/Cargo.toml engine_rust/Cargo.lock* ./engine_rust/
COPY engine_rust/src ./engine_rust/src/

# Build Rust components
WORKDIR /build/engine_rust
RUN cargo build --release

# Stage 2: Python runtime
FROM python:3.11-slim

LABEL maintainer="SONAR Team <team@sonar-forensics.org>"
LABEL description="Digital Forensics and Security Analysis Toolkit"
LABEL version="0.1.0"

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    SONAR_RUST_ENGINE=1 \
    SONAR_LOG_LEVEL=INFO \
    SONAR_CACHE_DIR=/app/.cache

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    # For PDF generation
    libpango-1.0-0 \
    libpangoft2-1.0-0 \
    libgdk-pixbuf2.0-0 \
    libffi-dev \
    shared-mime-info \
    # For media processing
    ffmpeg \
    libmagic1 \
    # Utilities
    file \
    git \
    && rm -rf /var/lib/apt/lists/*

# Create application directory
WORKDIR /app

# Copy Python requirements
COPY requirements.txt .
COPY setup.py .
COPY pyproject.toml .
COPY README.md .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt && \
    pip install --no-cache-dir -e .

# Copy application code
COPY core_python/ ./core_python/
COPY bindings/ ./bindings/
COPY tests/ ./tests/

# Copy built Rust artifacts from builder stage
COPY --from=rust-builder /build/engine_rust/target/release/libsonar_engine.* ./bindings/

# Create necessary directories
RUN mkdir -p /app/reports /app/uploads /app/.cache && \
    chmod -R 755 /app/reports /app/uploads

# Create non-root user for security
RUN useradd -m -u 1000 -s /bin/bash sonar && \
    chown -R sonar:sonar /app

USER sonar

# Expose port for web interface (if needed in future)
EXPOSE 8080

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import core_python; print('OK')" || exit 1

# Default command
ENTRYPOINT ["python", "-m", "core_python.cli"]
CMD ["--help"]
