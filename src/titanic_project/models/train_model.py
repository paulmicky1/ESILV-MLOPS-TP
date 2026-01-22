"""Model training utilities for the Titanic project."""

from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
import pandas as pd

from titanic_project.features.build_features import create_preprocessor


def create_model(n_estimators: int = 20, numeric_features=None, categorical_features=None):
    """
    Create a complete pipeline with preprocessing and Random Forest classifier.
    
    Args:
        n_estimators: Number of trees in the random forest
        numeric_features: List of numeric feature names
        categorical_features: List of categorical feature names
        
    Returns:
        Pipeline with preprocessor and classifier
    """
    preprocessor = create_preprocessor(numeric_features, categorical_features)
    
    pipe = Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", RandomForestClassifier(n_estimators=n_estimators)),
    ])
    
    return pipe


def train_model(pipe, X_train, y_train):
    """
    Train the model pipeline.
    
    Args:
        pipe: Pipeline to train
        X_train: Training features
        y_train: Training labels
        
    Returns:
        Trained pipeline
    """
    pipe.fit(X_train, y_train)
    return pipe


def evaluate_model(pipe, X_test, y_test, X_train=None, y_train=None):
    """
    Evaluate the model and print metrics.
    
    Args:
        pipe: Trained pipeline
        X_test: Test features
        y_test: Test labels
        X_train: Optional training features for training score
        y_train: Optional training labels for training score
    """
    test_score = pipe.score(X_test, y_test)
    print(f"{test_score:.1%} correct answers on the test data for validation")
    
    if X_train is not None and y_train is not None:
        train_score = pipe.score(X_train, y_train)
        print(f"{train_score:.1%} correct answers on the training data")
    
    print(20 * "-")
    print("Confusion matrix")
    print(confusion_matrix(y_test, pipe.predict(X_test)))


def split_data(X, y, test_size=0.1, random_state=None):
    """
    Split data into training and test sets.
    
    Args:
        X: Features
        y: Labels
        test_size: Proportion of data to use for testing
        random_state: Random state for reproducibility
        
    Returns:
        Tuple of (X_train, X_test, y_train, y_test)
    """
    return train_test_split(X, y, test_size=test_size, random_state=random_state)





