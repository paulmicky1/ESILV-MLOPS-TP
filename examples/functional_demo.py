"""
Demonstration of functional programming patterns with scikit-learn pipelines.

This script shows various functional programming concepts applied to
machine learning pipelines.
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

import pandas as pd
from titanic_project.features.functional import (
    compose,
    pipe,
    curry,
    make_transformer,
)
from titanic_project.features.functional_pipeline import (
    build_pipeline,
    create_pipeline_factory,
)
from titanic_project.features.custom_transformers import (
    extract_title,
    has_cabin,
    family_size,
)


def demonstrate_composition():
    """Demonstrate function composition."""
    print("=" * 60)
    print("Function Composition")
    print("=" * 60)
    
    # Simple composition example
    add_one = lambda x: x + 1
    multiply_by_two = lambda x: x * 2
    
    # Compose: apply functions right to left
    composed = compose(add_one, multiply_by_two)
    result = composed(3)  # (3 * 2) + 1 = 7
    print(f"compose(add_one, multiply_by_two)(3) = {result}")
    
    # Pipe: apply functions left to right
    piped = pipe(add_one, multiply_by_two)
    result = piped(3)  # (3 + 1) * 2 = 8
    print(f"pipe(add_one, multiply_by_two)(3) = {result}")


def demonstrate_currying():
    """Demonstrate function currying."""
    print("\n" + "=" * 60)
    print("Function Currying")
    print("=" * 60)
    
    # Original function
    def multiply(x, y, z):
        return x * y * z
    
    # Curry with first argument
    multiply_by_2 = curry(multiply, 2)
    result = multiply_by_2(3, 4)  # 2 * 3 * 4 = 24
    print(f"curry(multiply, 2)(3, 4) = {result}")


def demonstrate_pure_functions():
    """Demonstrate pure functions for feature engineering."""
    print("\n" + "=" * 60)
    print("Pure Functions for Feature Engineering")
    print("=" * 60)
    
    # Pure functions (no side effects)
    names = ["Braund, Mr. Owen Harris", "Cumings, Mrs. John Bradley"]
    titles = [extract_title(name) for name in names]
    print(f"Extracted titles: {titles}")
    
    cabins = ["C85", None, "E46"]
    has_cabin_list = [has_cabin(cabin) for cabin in cabins]
    print(f"Cabin indicators: {has_cabin_list}")
    
    family_sizes = [family_size(1, 0), family_size(0, 2), family_size(0, 0)]
    print(f"Family sizes: {family_sizes}")


def demonstrate_pipeline_factory():
    """Demonstrate pipeline factory pattern (higher-order function)."""
    print("\n" + "=" * 60)
    print("Pipeline Factory (Higher-Order Function)")
    print("=" * 60)
    
    numeric_features = ["Age", "Fare"]
    categorical_features = ["Embarked", "Sex"]
    
    # Create a factory function
    pipeline_factory = create_pipeline_factory(numeric_features, categorical_features)
    
    # Generate pipelines with different numbers of trees
    pipeline_10 = pipeline_factory(10)
    pipeline_50 = pipeline_factory(50)
    
    print(f"Pipeline with 10 trees: {pipeline_10.named_steps['classifier'].n_estimators}")
    print(f"Pipeline with 50 trees: {pipeline_50.named_steps['classifier'].n_estimators}")


def demonstrate_functional_transformer():
    """Demonstrate functional transformer wrapper."""
    print("\n" + "=" * 60)
    print("Functional Transformer Wrapper")
    print("=" * 60)
    
    # Pure function
    def square(x):
        return x ** 2
    
    # Wrap as transformer
    square_transformer = make_transformer(square)
    
    # Use in pipeline
    result = square_transformer.transform([1, 2, 3, 4])
    print(f"Square transformer applied to [1, 2, 3, 4]: {result}")


def main():
    """Run all demonstrations."""
    print("Functional Programming Patterns with scikit-learn Pipelines")
    print("=" * 60)
    
    demonstrate_composition()
    demonstrate_currying()
    demonstrate_pure_functions()
    demonstrate_pipeline_factory()
    demonstrate_functional_transformer()
    
    print("\n" + "=" * 60)
    print("All demonstrations completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()



