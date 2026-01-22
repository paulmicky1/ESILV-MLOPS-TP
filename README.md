# Titanic Project

Predicting Survival of an Individual on the Titanic 🚢

[![CI](https://github.com/USERNAME/REPO/workflows/CI/badge.svg)](https://github.com/USERNAME/REPO/actions)
[![Docker](https://github.com/USERNAME/REPO/workflows/Docker%20Build%20and%20Test/badge.svg)](https://github.com/USERNAME/REPO/actions)
[![Security](https://github.com/USERNAME/REPO/workflows/Security%20Scan/badge.svg)](https://github.com/USERNAME/REPO/actions)
[![Coverage](https://codecov.io/gh/USERNAME/REPO/branch/main/graph/badge.svg)](https://codecov.io/gh/USERNAME/REPO)

This project is based on data and the example challenge from the Kaggle community on Titanic data.

Based on the list of Titanic passengers and whether they survived or not, the goal is to predict the chance of survival of an individual based on their name, age, sex, family situation, economic status...

This project is inspired by https://www.kaggle.com/mukultiwari/titanic-top-14-with-random-forest

## Project Structure

```
titanic_project/
├── README.md
├── pyproject.toml
├── data/
│   ├── raw/          # Original, immutable data dump
│   ├── interim/      # Intermediate data that has been transformed
│   ├── processed/    # The final, canonical data sets for modeling
│   └── external/     # Data from third party sources
├── notebooks/        # Jupyter notebooks for exploration and analysis
├── src/
│   └── titanic_project/
│       ├── __init__.py
│       ├── data/     # Data processing scripts
│       ├── features/ # Feature engineering scripts
│       ├── models/   # Model training and evaluation scripts
│       └── visualization/ # Visualization scripts
├── reports/
│   ├── figures/      # Generated graphics and figures
│   └── report.md     # Final analysis report
├── references/       # Data dictionaries, manuals, and all other explanatory materials
└── docs/            # Additional documentation
```

## Installation

Install the project dependencies:

```bash
pip install -e .
```

Or using uv:

```bash
uv sync
```

## Installation

### Basic Installation

Install the project dependencies:

```bash
pip install -e .
```

Or using uv:

```bash
uv sync
```

### Development Installation

For development with testing and linting tools:

```bash
pip install -e ".[dev]"
pre-commit install
```

## Usage

### Running the Training Script

```bash
# With default parameters
python titanic.py

# With custom number of trees
python titanic.py --n-trees 50
```

### Using Jupyter Notebooks

See the notebooks in the `notebooks/` directory for exploratory data analysis and model development.

### Using Docker

#### Quick Start

```bash
# Build Docker image
make docker-build

# Start development container
make docker-dev

# Or use docker-compose directly
docker-compose up -d dev
```

#### Development Environment

```bash
# Start development container
make docker-dev

# Execute commands in container
docker-compose exec dev pytest tests/ -v
docker-compose exec dev python titanic.py --n-trees 20
docker-compose exec dev bash  # Enter container shell
```

#### Jupyter Lab

```bash
# Start Jupyter Lab server
make docker-jupyter

# Access at http://localhost:8888
```

#### Running Tests

```bash
# Run tests in Docker
make docker-test

# Or manually
docker-compose --profile test up test
```

#### Production

```bash
# Build production image
make docker-build-prod

# Start production container
make docker-prod
```

#### VS Code Dev Containers

1. Install the [Dev Containers extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)
2. Open project in VS Code
3. Press `F1` → "Dev Containers: Reopen in Container"
4. VS Code will build and start the container automatically

For more details, see [Docker Guide](docs/TP7_Docker_Guide.md).

#### Manual Docker Commands

```bash
docker build -t titanic-project:latest .
docker run -v $(pwd)/data:/app/data titanic-project:latest
```

### Using Make

```bash
make install    # Install dependencies
make test       # Run tests
make lint       # Run linters
make format     # Format code
make docker-build  # Build Docker image
make docker-run    # Run Docker container
```

## Testing

Run tests with pytest:

```bash
pytest tests/ -v
```

Run tests with coverage:

```bash
pytest tests/ -v --cov=src/titanic_project --cov-report=html
```

## Code Quality

### Linting

```bash
black --check src/ tests/ main.py
ruff check src/ tests/ main.py
mypy src/ --ignore-missing-imports
```

### Formatting

```bash
black src/ tests/ main.py
ruff check --fix src/ tests/ main.py
```

Pre-commit hooks will automatically run these checks on commit.

## CI/CD

The project uses GitHub Actions for comprehensive continuous integration and deployment:

### Workflows

- **CI** (`ci.yml`): Main CI pipeline with testing, linting, type checking, and building
- **Docker** (`docker.yml`): Docker image building and testing
- **Security** (`security.yml`): Security scanning and vulnerability checks
- **Release** (`release.yml`): Automated releases and package publishing
- **PR Checks** (`pr-checks.yml`): Pull request validation

### Features

- ✅ Multi-version Python testing (3.11, 3.12)
- ✅ Code quality checks (black, ruff, mypy, pylint)
- ✅ Test coverage reporting with Codecov
- ✅ Docker image building and security scanning
- ✅ Automated dependency updates with Dependabot
- ✅ Security vulnerability scanning
- ✅ Automated releases and publishing

See `.github/workflows/` for all workflow definitions and [CI/CD Guide](docs/TP8_CI_CD_Guide.md) for detailed documentation.

## Configuration

Create a `.env` file at the project root for API tokens and sensitive configuration:

```bash
cp .env.example .env
```

Then edit `.env` and set your API token:

```
JETON_API=$YOUR_TOKEN_HERE
```

**Important:** The `.env` file is ignored by Git (see `.gitignore`). Never commit secrets or API tokens to version control.

## Running the Script

The main training script `titanic.py` supports command-line arguments:

```bash
# Run with default parameters (20 trees)
python titanic.py

# Run with custom number of trees
python titanic.py --n-trees 2
python titanic.py --n-trees 10
python titanic.py --n-trees 50
```

Or using `uv`:

```bash
uv run python titanic.py --n-trees 50
```

## Data

The dataset from Kaggle has been placed in `data/raw/`:

* `train.csv` contains the training data, that is, the variables describing individuals and whether they survived or not
* `test.csv` contains only the description of individuals for whom we need to predict the chances of survival

## Project Structure

```
titanic_project/
├── README.md
├── pyproject.toml
├── pytest.ini
├── Makefile
├── Dockerfile
├── docker-compose.yml
├── .pre-commit-config.yaml
├── .github/
│   └── workflows/
│       └── ci.yml
├── data/
│   ├── raw/          # Original, immutable data dump
│   ├── interim/      # Intermediate data that has been transformed
│   ├── processed/    # The final, canonical data sets for modeling
│   └── external/     # Data from third party sources
├── notebooks/        # Jupyter notebooks for exploration and analysis
├── src/
│   └── titanic_project/
│       ├── __init__.py
│       ├── data/     # Data processing scripts
│       ├── features/ # Feature engineering scripts
│       ├── models/   # Model training and evaluation scripts
│       └── visualization/ # Visualization scripts
├── tests/            # Test files
├── reports/
│   ├── figures/      # Generated graphics and figures
│   └── report.md     # Final analysis report
├── references/       # Data dictionaries, manuals, and all other explanatory materials
└── docs/            # Additional documentation
```

## License

[Add your license here]

