# Multi-stage Dockerfile for Titanic ML Project
# Stage 1: Base image with system dependencies
FROM python:3.14-slim as base

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_DEFAULT_TIMEOUT=100

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    g++ \
    make \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Set work directory
WORKDIR /app

# Stage 2: Dependencies
FROM base as dependencies

# Copy dependency files
COPY pyproject.toml ./

# Install dependencies
RUN pip install --upgrade pip setuptools wheel && \
    pip install -e ".[dev]"

# Stage 3: Development image
FROM dependencies as development

# Copy source code
COPY src/ ./src/
COPY tests/ ./tests/
COPY notebooks/ ./notebooks/
COPY data/ ./data/
COPY reports/ ./reports/
COPY docs/ ./docs/
COPY .env.example ./.env.example
COPY README.md ./
COPY Makefile ./
COPY pytest.ini ./
COPY .pre-commit-config.yaml ./

# Set Python path
ENV PYTHONPATH=/app

# Expose port for Jupyter (if needed)
EXPOSE 8888

# Default command for development
CMD ["python", "-m", "pytest", "tests/", "-v"]

# Stage 4: Production image
FROM dependencies as production

# Copy only necessary files for production
COPY src/ ./src/
COPY README.md ./
COPY .env.example ./.env.example

# Set Python path
ENV PYTHONPATH=/app

# Create non-root user for security
RUN useradd -m -u 1000 appuser && \
    chown -R appuser:appuser /app

USER appuser

# Default command for production
CMD ["python", "-c", "print('Titanic ML Project - Production Ready')"]
