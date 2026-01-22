# Functional Programming and scikit-learn Pipelines

This document describes the functional programming patterns implemented for TP5.

## Overview

The implementation demonstrates functional programming principles applied to scikit-learn pipelines:

1. **Function Composition** - Combining functions to create complex transformations
2. **Higher-Order Functions** - Functions that take or return other functions
3. **Pure Functions** - Functions without side effects for feature engineering
4. **Currying** - Partial application of function arguments
5. **Functional Transformers** - Wrapping pure functions as scikit-learn transformers

## Modules

### `src/titanic_project/features/functional.py`

Core functional programming utilities:

- `compose(*functions)` - Compose multiple functions (right to left)
- `pipe(*functions)` - Pipe functions (left to right)
- `curry(func, *args, **kwargs)` - Partially apply arguments
- `map_transform(transform_func)` - Higher-order function for mapping
- `filter_transform(predicate)` - Higher-order function for filtering
- `FunctionalTransformer` - Wrapper to use pure functions as transformers
- `make_transformer(func)` - Factory for creating functional transformers

### `src/titanic_project/features/custom_transformers.py`

Custom transformers using functional patterns:

- `extract_title(name)` - Pure function to extract title from name
- `has_cabin(cabin)` - Pure function to check cabin presence
- `family_size(sibsp, parch)` - Pure function to calculate family size
- `TitleExtractor`, `CabinIndicator`, `FamilySizeCalculator` - Transformer classes
- `create_feature_extractor()` - Function that returns a feature extraction function

### `src/titanic_project/features/functional_pipeline.py`

Functional pipeline builder:

- `create_numeric_transformer()` - Creates numeric preprocessing pipeline
- `create_categorical_transformer()` - Creates categorical preprocessing pipeline
- `create_preprocessor(numeric_features, categorical_features)` - Creates ColumnTransformer
- `create_classifier(n_estimators)` - Creates classifier
- `build_pipeline(...)` - Builds complete pipeline using functional composition
- `create_pipeline_factory(...)` - Higher-order function that returns pipeline factory

## Usage Examples

### Function Composition

```python
from titanic_project.features.functional import compose, pipe

# Compose functions (right to left)
add_one = lambda x: x + 1
multiply_by_two = lambda x: x * 2
composed = compose(add_one, multiply_by_two)
result = composed(3)  # (3 * 2) + 1 = 7

# Pipe functions (left to right)
piped = pipe(add_one, multiply_by_two)
result = piped(3)  # (3 + 1) * 2 = 8
```

### Pure Functions for Feature Engineering

```python
from titanic_project.features.custom_transformers import extract_title, has_cabin

# Pure functions (no side effects)
names = ["Braund, Mr. Owen Harris", "Cumings, Mrs. John Bradley"]
titles = [extract_title(name) for name in names]
```

### Functional Pipeline Builder

```python
from titanic_project.features.functional_pipeline import build_pipeline

# Build pipeline using functional composition
pipeline = build_pipeline(
    numeric_features=["Age", "Fare"],
    categorical_features=["Embarked", "Sex"],
    n_estimators=20
)
```

### Pipeline Factory (Higher-Order Function)

```python
from titanic_project.features.functional_pipeline import create_pipeline_factory

# Create a factory function
factory = create_pipeline_factory(
    numeric_features=["Age", "Fare"],
    categorical_features=["Embarked", "Sex"]
)

# Generate pipelines with different configurations
pipeline_10 = factory(10)
pipeline_50 = factory(50)
```

### Functional Transformers

```python
from titanic_project.features.functional import make_transformer

# Wrap a pure function as a transformer
def square(x):
    return x ** 2

square_transformer = make_transformer(square)
result = square_transformer.transform([1, 2, 3, 4])
```

## Benefits

1. **Composability** - Functions can be easily combined and reused
2. **Testability** - Pure functions are easier to test
3. **Readability** - Functional code often reads more clearly
4. **Reusability** - Higher-order functions enable code reuse
5. **Immutability** - Pure functions don't modify input data

## Running the Demo

```bash
uv run python examples/functional_demo.py
```

This will demonstrate all functional programming patterns.



