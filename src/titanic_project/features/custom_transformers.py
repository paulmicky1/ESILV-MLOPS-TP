"""
Custom transformers using functional programming patterns.

These transformers demonstrate functional programming principles
while maintaining compatibility with scikit-learn pipelines.
"""
from typing import Any
from typing import Callable, Optional
import pandas as pd
import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin

from titanic_project.features.functional import (
    FunctionalTransformer,
    make_transformer,
    compose,
    pipe,
)


def extract_title(name: str) -> str:
    """
    Extract title from passenger name (pure function).
    
    Args:
        name: Full passenger name
        
    Returns:
        Extracted title
    """
    if pd.isna(name):
        return "Unknown"
    name_parts = name.split(",")
    if len(name_parts) > 1:
        title = name_parts[1].split(".")[0].strip()
        return title
    return "Unknown"


def has_cabin(cabin: Any) -> int:
    """
    Check if passenger has a cabin (pure function).
    
    Args:
        cabin: Cabin value
        
    Returns:
        1 if cabin exists, 0 otherwise
    """
    return 1 if pd.notna(cabin) and str(cabin).strip() != "" else 0


def family_size(sibsp: int, parch: int) -> int:
    """
    Calculate family size (pure function).
    
    Args:
        sibsp: Number of siblings/spouses
        parch: Number of parents/children
        
    Returns:
        Total family size
    """
    return sibsp + parch + 1  # +1 for the passenger themselves


class TitleExtractor(BaseEstimator, TransformerMixin):
    """Extract title from passenger names."""
    
    def fit(self, X, y=None):
        """Fit the transformer."""
        return self
    
    def transform(self, X):
        """Extract titles from names."""
        if isinstance(X, pd.DataFrame):
            if "Name" in X.columns:
                return X["Name"].apply(extract_title)
            return pd.Series(["Unknown"] * len(X))
        return pd.Series([extract_title(str(name)) for name in X])


class CabinIndicator(BaseEstimator, TransformerMixin):
    """Create binary indicator for cabin presence."""
    
    def fit(self, X, y=None):
        """Fit the transformer."""
        return self
    
    def transform(self, X):
        """Create cabin indicator."""
        if isinstance(X, pd.DataFrame):
            if "Cabin" in X.columns:
                return X["Cabin"].apply(has_cabin)
            return pd.Series([0] * len(X))
        return pd.Series([has_cabin(cabin) for cabin in X])


class FamilySizeCalculator(BaseEstimator, TransformerMixin):
    """Calculate family size from SibSp and Parch."""
    
    def fit(self, X, y=None):
        """Fit the transformer."""
        return self
    
    def transform(self, X):
        """Calculate family size."""
        if isinstance(X, pd.DataFrame):
            sibsp = X.get("SibSp", pd.Series([0] * len(X)))
            parch = X.get("Parch", pd.Series([0] * len(X)))
            return pd.Series([
                family_size(int(s), int(p)) 
                for s, p in zip(sibsp, parch)
            ])
        return pd.Series([1] * len(X))


def create_feature_extractor() -> Callable:
    """
    Create a feature extraction function using functional composition.
    
    Returns:
        Function that extracts all custom features
    """
    def extract_features(df: pd.DataFrame) -> pd.DataFrame:
        """Extract all custom features."""
        df = df.copy()
        
        # Extract title
        if "Name" in df.columns:
            df["Title"] = df["Name"].apply(extract_title)
        
        # Cabin indicator
        if "Cabin" in df.columns:
            df["HasCabin"] = df["Cabin"].apply(has_cabin)
        
        # Family size
        if "SibSp" in df.columns and "Parch" in df.columns:
            df["FamilySize"] = df.apply(
                lambda row: family_size(row["SibSp"], row["Parch"]), 
                axis=1
            )
        
        return df
    
    return extract_features


# Functional transformer versions
title_extractor_func = make_transformer(
    lambda X: X["Name"].apply(extract_title) if isinstance(X, pd.DataFrame) and "Name" in X.columns 
    else pd.Series(["Unknown"] * len(X))
)

cabin_indicator_func = make_transformer(
    lambda X: X["Cabin"].apply(has_cabin) if isinstance(X, pd.DataFrame) and "Cabin" in X.columns
    else pd.Series([0] * len(X))
)



