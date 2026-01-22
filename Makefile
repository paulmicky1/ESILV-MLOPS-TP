.PHONY: help install test lint format format-fix check run clean docker-build docker-run docker-dev docker-prod docker-jupyter docker-test docker-down

help:
	@echo "Available commands:"
	@echo "  make install        - Install project and dependencies"
	@echo "  make test           - Run tests"
	@echo "  make lint           - Run PyLint on titanic.py"
	@echo "  make format         - Preview formatting changes with Black"
	@echo "  make format-fix     - Format code with Black"
	@echo "  make check          - Run PyLint and preview Black changes"
	@echo "  make run            - Run titanic.py script"
	@echo "  make clean          - Clean cache and build files"
	@echo ""
	@echo "Docker commands:"
	@echo "  make docker-build   - Build Docker image"
	@echo "  make docker-dev     - Start development container"
	@echo "  make docker-prod    - Start production container"
	@echo "  make docker-jupyter - Start Jupyter Lab server"
	@echo "  make docker-test    - Run tests in Docker"
	@echo "  make docker-down    - Stop all Docker containers"

install:
	uv sync --extra dev
	pre-commit install

test:
	pytest tests/ -v --cov=src/titanic_project --cov-report=html

lint:
	uv run pylint titanic.py

format:
	uv run black titanic.py --diff --color

format-fix:
	uv run black titanic.py

check:
	uv run pylint titanic.py
	uv run black titanic.py --diff

run:
	uv run python titanic.py

clean:
	find . -type d -name __pycache__ -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -r {} +
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov
	rm -rf dist
	rm -rf build

docker-build:
	docker build -t titanic-project:latest .

docker-build-dev:
	docker build --target development -t titanic-project:dev .

docker-build-prod:
	docker build --target production -t titanic-project:prod .

docker-dev:
	docker-compose up -d dev
	@echo "Development container started. Use 'docker-compose exec dev bash' to enter."

docker-prod:
	docker-compose --profile production up -d prod
	@echo "Production container started."

docker-jupyter:
	docker-compose --profile jupyter up -d jupyter
	@echo "Jupyter Lab available at http://localhost:8888"

docker-test:
	docker-compose --profile test up test

docker-down:
	docker-compose down
	docker-compose --profile jupyter down
	docker-compose --profile test down
	docker-compose --profile production down


