# TP6: Testing and Continuous Integration with Pytest

## Overview

This document describes the comprehensive testing setup implemented for the Titanic ML project, following TP6 requirements for Testing and Continuous Integration with Pytest.

## Test Architecture

### Test Organization

Tests are organized into the following modules:

1. **Unit Tests** - Test individual components in isolation
   - `test_data.py` - Data loading functions
   - `test_features.py` - Feature engineering
   - `test_models.py` - Model training and evaluation
   - `test_visualization.py` - Visualization functions
   - `test_functional.py` - Functional programming utilities
   - `test_custom_transformers.py` - Custom transformers

2. **Integration Tests** - Test complete workflows
   - `test_integration.py` - End-to-end pipeline tests

3. **Test Infrastructure**
   - `conftest.py` - Shared fixtures and configuration
   - `pytest.ini` - Pytest configuration

## Key Features

### 1. Comprehensive Test Coverage

- **Unit Tests**: Test individual functions and classes
- **Integration Tests**: Test complete ML pipelines
- **Parametrized Tests**: Test multiple inputs efficiently
- **Edge Case Testing**: Handle None, NaN, empty values

### 2. Test Fixtures

Reusable fixtures in `conftest.py`:

```python
@pytest.fixture
def sample_data():
    """Sample Titanic-like data for testing."""
    return pd.DataFrame({...})

@pytest.fixture
def training_data():
    """Load actual training data for integration tests."""
    return load_training_data(data_dir="data/raw")
```

### 3. Test Markers

Tests are organized using pytest markers:

- `@pytest.mark.unit` - Unit tests
- `@pytest.mark.integration` - Integration tests
- `@pytest.mark.slow` - Slow-running tests
- `@pytest.mark.functional` - Functional programming tests

### 4. Parametrized Tests

Example of parametrized testing:

```python
@pytest.mark.parametrize("input_val,expected", [
    (0, 0),
    (1, 2),
    (5, 10),
])
def test_function_parametrized(input_val, expected):
    assert function(input_val) == expected
```

### 5. Coverage Reporting

- Minimum coverage: 70%
- HTML reports: `htmlcov/`
- XML reports: `coverage.xml` (for CI/CD)
- Terminal reports: Real-time coverage in terminal

## Running Tests

### Basic Commands

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ -v --cov=src/titanic_project --cov-report=html

# Run specific test categories
pytest tests/ -v -m "unit"
pytest tests/ -v -m "integration"
pytest tests/ -v -m "not slow"

# Run specific test file
pytest tests/test_data.py -v
```

### Test Categories

```bash
# Unit tests only (fast)
pytest tests/ -v -m "not slow and not integration"

# Integration tests
pytest tests/ -v -m "integration"

# Functional programming tests
pytest tests/ -v -m "functional"

# Skip slow tests
pytest tests/ -v -m "not slow"
```

## Continuous Integration

### GitHub Actions Workflow

The CI/CD pipeline (`.github/workflows/ci.yml`) includes:

1. **Multi-version Testing**
   - Python 3.11
   - Python 3.12

2. **Test Execution**
   - Run all tests with coverage
   - Run tests by category
   - Generate coverage reports

3. **Code Quality**
   - Linting with `black`, `ruff`, `mypy`
   - Type checking
   - Format checking

4. **Coverage Upload**
   - Upload to Codecov
   - Generate HTML reports
   - Track coverage trends

### CI Triggers

- Push to `main`, `master`, `develop` branches
- Pull requests
- Manual workflow dispatch

## Test Examples

### Unit Test Example

```python
@pytest.mark.unit
class TestDataLoading:
    """Tests for data loading functions."""
    
    def test_load_training_data(self):
        """Test that training data loads correctly."""
        data = load_training_data(data_dir="data/raw")
        
        assert isinstance(data, pd.DataFrame)
        assert len(data) > 0
        assert "Survived" in data.columns
```

### Integration Test Example

```python
@pytest.mark.integration
class TestModelPipeline:
    """Integration tests for model training pipeline."""
    
    def test_complete_training_pipeline(self, training_data):
        """Test complete model training pipeline."""
        # Prepare data
        y = training_data["Survived"].dropna()
        X = training_data.drop("Survived", axis="columns")
        X = X.loc[y.index]
        
        # Split, train, and evaluate
        X_train, X_test, y_train, y_test = split_data(X, y, test_size=0.2)
        model = create_model(n_estimators=10)
        model = train_model(model, X_train, y_train)
        predictions = model.predict(X_test)
        
        assert len(predictions) == len(X_test)
        assert all(pred in [0, 1] for pred in predictions)
```

### Parametrized Test Example

```python
@pytest.mark.parametrize("sibsp,parch,expected", [
    (0, 0, 1),  # Alone
    (1, 0, 2),  # 1 sibling
    (0, 1, 2),  # 1 parent/child
    (1, 1, 3),  # 1 sibling + 1 parent/child
])
def test_family_size_parametrized(sibsp, parch, expected):
    """Test family_size with parametrized inputs."""
    assert family_size(sibsp, parch) == expected
```

## Coverage Goals

- **Minimum Coverage**: 70%
- **Target Coverage**: 80%+
- **Critical Paths**: 90%+

Coverage reports are generated automatically and tracked in CI/CD.

## Best Practices

1. **Use Fixtures** - Reuse common test data and setup
2. **Parametrize** - Test multiple inputs efficiently
3. **Test Edge Cases** - Include None, NaN, empty values
4. **Clear Assertions** - Use descriptive assertion messages
5. **Fast Tests** - Keep unit tests fast, mark slow tests
6. **Integration Tests** - Test complete workflows
7. **Documentation** - Document test purpose and approach

## Test Statistics

- **Total Test Files**: 8
- **Test Categories**: Unit, Integration, Functional
- **Fixtures**: 9 reusable fixtures
- **Parametrized Tests**: Multiple parametrized test cases
- **Coverage Target**: 70% minimum

## Continuous Improvement

The test suite is designed to:

- Catch regressions early
- Document expected behavior
- Enable confident refactoring
- Support continuous integration
- Provide fast feedback loops

## Resources

- [Pytest Documentation](https://docs.pytest.org/)
- [Pytest Markers](https://docs.pytest.org/en/stable/how-to/mark.html)
- [Pytest Fixtures](https://docs.pytest.org/en/stable/fixture.html)
- [Coverage.py](https://coverage.readthedocs.io/)


