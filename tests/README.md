# Testing Guide

This directory contains comprehensive tests for the Titanic ML project, implementing TP6 requirements for Testing and Continuous Integration with Pytest.

## Test Structure

### Test Files

- `conftest.py` - Shared fixtures and pytest configuration
- `test_data.py` - Tests for data loading functions
- `test_features.py` - Tests for feature engineering
- `test_models.py` - Tests for model training and evaluation
- `test_visualization.py` - Tests for visualization functions
- `test_functional.py` - Tests for functional programming utilities
- `test_custom_transformers.py` - Tests for custom transformers
- `test_integration.py` - Integration tests for complete pipelines

## Running Tests

### Run All Tests

```bash
pytest tests/ -v
```

### Run with Coverage

```bash
pytest tests/ -v --cov=src/titanic_project --cov-report=html
```

### Run Specific Test Categories

```bash
# Unit tests only
pytest tests/ -v -m "not slow and not integration"

# Integration tests only
pytest tests/ -v -m "integration"

# Functional programming tests
pytest tests/ -v -m "functional"

# Skip slow tests
pytest tests/ -v -m "not slow"
```

### Run Specific Test Files

```bash
# Run data tests
pytest tests/test_data.py -v

# Run functional tests
pytest tests/test_functional.py -v

# Run integration tests
pytest tests/test_integration.py -v
```

## Test Markers

Tests are organized using pytest markers:

- `@pytest.mark.unit` - Unit tests for individual components
- `@pytest.mark.integration` - Integration tests for complete workflows
- `@pytest.mark.slow` - Tests that take longer to run
- `@pytest.mark.functional` - Tests for functional programming components

## Fixtures

Common fixtures are defined in `conftest.py`:

- `sample_data` - Sample Titanic-like DataFrame
- `sample_data_with_missing` - Sample data with missing values
- `numeric_features` - List of numeric feature names
- `categorical_features` - List of categorical feature names
- `training_data` - Actual training data for integration tests
- `simple_functions` - Simple functions for testing composition
- `sample_names` - Sample passenger names
- `sample_cabins` - Sample cabin values
- `sample_family_data` - Sample family data (SibSp, Parch)

## Coverage

The project aims for at least 70% code coverage. Coverage reports are generated in:

- `htmlcov/` - HTML coverage report
- `coverage.xml` - XML coverage report for CI/CD

## Continuous Integration

Tests are automatically run on:

- Push to main/master/develop branches
- Pull requests
- Multiple Python versions (3.11, 3.12)

See `.github/workflows/ci.yml` for CI configuration.

## Best Practices

1. **Use fixtures** - Reuse common test data and setup
2. **Parametrize tests** - Test multiple inputs efficiently
3. **Test edge cases** - Include None, NaN, empty values
4. **Integration tests** - Test complete workflows
5. **Clear assertions** - Use descriptive assertion messages
6. **Fast tests** - Keep unit tests fast, mark slow tests appropriately

## Example Test

```python
@pytest.mark.unit
class TestExample:
    """Example test class."""
    
    def test_example_function(self, sample_data):
        """Test example function."""
        result = example_function(sample_data)
        assert result is not None
        assert len(result) > 0
    
    @pytest.mark.parametrize("input_val,expected", [
        (0, 0),
        (1, 2),
        (5, 10),
    ])
    def test_example_parametrized(self, input_val, expected):
        """Test with parametrized inputs."""
        result = example_function(input_val)
        assert result == expected
```


