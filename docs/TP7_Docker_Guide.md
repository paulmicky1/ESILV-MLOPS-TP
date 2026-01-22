# TP7: Reproducible Development with Docker & Dev Containers

## Overview

This guide explains how to use Docker and Dev Containers for reproducible development in the Titanic ML project.

## Table of Contents

1. [Docker Setup](#docker-setup)
2. [Dev Containers](#dev-containers)
3. [Docker Compose](#docker-compose)
4. [Usage Examples](#usage-examples)
5. [Best Practices](#best-practices)

## Docker Setup

### Multi-Stage Dockerfile

The project uses a multi-stage Dockerfile with four stages:

1. **Base**: System dependencies and Python setup
2. **Dependencies**: Python package installation
3. **Development**: Full development environment with source code
4. **Production**: Minimal production image with only necessary files

### Building Docker Images

#### Build all stages:

```bash
docker build -t titanic-project:latest .
```

#### Build specific stage:

```bash
# Development image
docker build --target development -t titanic-project:dev .

# Production image
docker build --target production -t titanic-project:prod .
```

### Running Docker Containers

#### Development container:

```bash
docker run -it --rm \
  -v $(pwd)/src:/app/src \
  -v $(pwd)/tests:/app/tests \
  -v $(pwd)/data:/app/data \
  -e PYTHONPATH=/app \
  titanic-project:dev \
  bash
```

#### Production container:

```bash
docker run -it --rm \
  -v $(pwd)/data:/app/data:ro \
  titanic-project:prod
```

## Dev Containers

### VS Code Dev Container

The project includes a complete Dev Container configuration for VS Code.

#### Setup:

1. Install the [Dev Containers extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers) in VS Code
2. Open the project in VS Code
3. Press `F1` and select "Dev Containers: Reopen in Container"
4. VS Code will build and start the container

#### Features:

- **Pre-configured Python environment** with all dependencies
- **VS Code extensions** automatically installed:
  - Python
  - Pylance
  - Black Formatter
  - Ruff
  - Pytest
  - Jupyter
- **Automatic workspace mounting**
- **Port forwarding** for Jupyter (8888)
- **Post-create commands** for setup

#### Customization:

Edit `.devcontainer/devcontainer.json` to customize:
- Additional VS Code extensions
- Environment variables
- Port forwarding
- Post-create commands

## Docker Compose

### Services

The `docker-compose.yml` defines multiple services:

1. **dev**: Development environment
2. **prod**: Production environment
3. **jupyter**: Jupyter Lab server
4. **test**: Testing environment

### Usage

#### Start development environment:

```bash
docker-compose up dev
```

#### Start with specific profile:

```bash
# Jupyter Lab
docker-compose --profile jupyter up jupyter

# Run tests
docker-compose --profile test up test

# Production
docker-compose --profile production up prod
```

#### Using profiles:

```bash
# Development (default)
docker-compose up dev

# Production with profile
docker-compose --profile production up prod

# Jupyter with profile
docker-compose --profile jupyter up jupyter

# Test with profile
docker-compose --profile test up test
```

### Service Details

#### Development Service

```bash
# Start in background
docker-compose up -d dev

# Execute commands
docker-compose exec dev python -m pytest tests/ -v
docker-compose exec dev python titanic.py --n-trees 10

# View logs
docker-compose logs -f dev

# Stop
docker-compose stop dev
```

#### Jupyter Service

```bash
# Start Jupyter Lab
docker-compose --profile jupyter up -d jupyter

# Access at http://localhost:8888
# Stop with
docker-compose --profile jupyter down
```

#### Test Service

```bash
# Run tests
docker-compose --profile test up test

# Run with coverage
docker-compose --profile test run test pytest tests/ -v --cov=src/titanic_project
```

## Usage Examples

### Example 1: Development Workflow

```bash
# Start development container
docker-compose up -d dev

# Run tests
docker-compose exec dev pytest tests/ -v

# Run linting
docker-compose exec dev black --check src/
docker-compose exec dev ruff check src/

# Run the main script
docker-compose exec dev python titanic.py --n-trees 20
```

### Example 2: Jupyter Notebooks

```bash
# Start Jupyter
docker-compose --profile jupyter up -d jupyter

# Access notebooks at http://localhost:8888
# Notebooks are in ./notebooks directory
```

### Example 3: Testing in Container

```bash
# Run all tests
docker-compose --profile test up test

# Run specific test file
docker-compose --profile test run test pytest tests/test_data.py -v

# Run with coverage
docker-compose --profile test run test pytest tests/ --cov=src/titanic_project --cov-report=html
```

### Example 4: Production Deployment

```bash
# Build production image
docker build --target production -t titanic-project:prod .

# Run production container
docker run -d \
  --name titanic-prod \
  -v $(pwd)/data:/app/data:ro \
  -v $(pwd)/reports:/app/reports \
  titanic-project:prod \
  python titanic.py --n-trees 50
```

## Best Practices

### 1. Use Multi-Stage Builds

- Separate development and production images
- Minimize production image size
- Include only necessary dependencies

### 2. Volume Mounting

- **Development**: Mount source code for live editing
- **Production**: Mount data as read-only
- Use named volumes for persistent data

### 3. Environment Variables

- Use `.env` files for configuration
- Never commit secrets to Docker images
- Use Docker secrets for sensitive data

### 4. Layer Caching

- Order Dockerfile commands from least to most frequently changing
- Copy dependency files before source code
- Use `.dockerignore` to exclude unnecessary files

### 5. Security

- Run containers as non-root user
- Use minimal base images
- Keep images updated
- Scan images for vulnerabilities

### 6. Development Workflow

- Use Dev Containers for consistent environments
- Use docker-compose for multi-service setups
- Keep development and production configs separate

## Troubleshooting

### Container won't start

```bash
# Check logs
docker-compose logs dev

# Rebuild image
docker-compose build --no-cache dev
```

### Permission issues

```bash
# Fix file permissions
docker-compose exec dev chown -R vscode:vscode /workspace
```

### Port conflicts

```bash
# Change port in docker-compose.yml
ports:
  - "8889:8888"  # Use 8889 instead of 8888
```

### Volume mounting issues

```bash
# Check mount points
docker-compose exec dev ls -la /app

# Verify paths exist
docker-compose config
```

## Additional Resources

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [VS Code Dev Containers](https://code.visualstudio.com/docs/remote/containers)
- [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)

