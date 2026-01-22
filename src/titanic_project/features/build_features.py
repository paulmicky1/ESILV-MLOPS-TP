"""Feature engineering utilities for the Titanic project."""

from sklearn.preprocessing import MinMaxScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer


def create_preprocessor(numeric_features=None, categorical_features=None):
    """
    Create a preprocessing pipeline for the Titanic dataset.
    
    Args:
        numeric_features: List of numeric feature names
        categorical_features: List of categorical feature names
        
    Returns:
        ColumnTransformer for preprocessing
    """
    if numeric_features is None:
        numeric_features = ["Age", "Fare"]
    if categorical_features is None:
        categorical_features = ["Embarked", "Sex"]
    
    numeric_transformer = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", MinMaxScaler()),
    ])
    
    categorical_transformer = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder()),
    ])
    
    preprocessor = ColumnTransformer(
        transformers=[
            ("Preprocessing numerical", numeric_transformer, numeric_features),
            ("Preprocessing categorical", categorical_transformer, categorical_features),
        ]
    )
    
    return preprocessor





