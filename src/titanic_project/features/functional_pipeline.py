"""
Functional pipeline builder for scikit-learn.

This module demonstrates functional programming patterns for
building and composing scikit-learn pipelines.
"""

from functools import reduce, partial
from typing import Callable, List, Tuple, Any
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier

from titanic_project.features.functional import compose, pipe, make_transformer


def create_numeric_transformer() -> Pipeline:
    """
    Create numeric transformer pipeline using functional composition.
    
    Returns:
        Pipeline for numeric features
    """
    return Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", MinMaxScaler()),
        ]
    )


def create_categorical_transformer() -> Pipeline:
    """
    Create categorical transformer pipeline.
    
    Returns:
        Pipeline for categorical features
    """
    return Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder()),
        ]
    )


def create_preprocessor(
    numeric_features: List[str], categorical_features: List[str]
) -> ColumnTransformer:
    """
    Create preprocessor using functional composition.
    
    Args:
        numeric_features: List of numeric feature names
        categorical_features: List of categorical feature names
        
    Returns:
        ColumnTransformer with numeric and categorical transformers
    """
    numeric_transformer = create_numeric_transformer()
    categorical_transformer = create_categorical_transformer()
    
    return ColumnTransformer(
        transformers=[
            ("Preprocessing numerical", numeric_transformer, numeric_features),
            ("Preprocessing categorical", categorical_transformer, categorical_features),
        ]
    )


def create_classifier(n_estimators: int = 20) -> RandomForestClassifier:
    """
    Create classifier with specified parameters.
    
    Args:
        n_estimators: Number of trees
        
    Returns:
        RandomForestClassifier instance
    """
    return RandomForestClassifier(n_estimators=n_estimators)


def build_pipeline(
    numeric_features: List[str],
    categorical_features: List[str],
    n_estimators: int = 20,
) -> Pipeline:
    """
    Build complete pipeline using functional composition.
    
    Args:
        numeric_features: List of numeric feature names
        categorical_features: List of categorical feature names
        n_estimators: Number of trees in random forest
        
    Returns:
        Complete Pipeline
    """
    preprocessor = create_preprocessor(numeric_features, categorical_features)
    classifier = create_classifier(n_estimators)
    
    return Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("classifier", classifier),
        ]
    )


# Higher-order function for creating pipelines with different configurations
def create_pipeline_factory(
    numeric_features: List[str], categorical_features: List[str]
) -> Callable[[int], Pipeline]:
    """
    Create a factory function that generates pipelines with different
    numbers of trees (demonstrates currying).
    
    Args:
        numeric_features: List of numeric feature names
        categorical_features: List of categorical feature names
        
    Returns:
        Function that takes n_estimators and returns a Pipeline
    """
    def pipeline_factory(n_estimators: int) -> Pipeline:
        return build_pipeline(numeric_features, categorical_features, n_estimators)
    
    return pipeline_factory


# Function composition example: chain multiple transformations
def apply_transformations(
    *transformations: Callable
) -> Callable:
    """
    Compose multiple transformation functions.
    
    Args:
        *transformations: Transformation functions to apply
        
    Returns:
        Composed transformation function
    """
    return compose(*transformations)



