"""Tests for model training functions."""

import pytest
import pandas as pd
import numpy as np
from pathlib import Path
import sys

# Add src to path if needed (though running via 'uv run pytest' usually handles this)
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from titanic_project.models.train_model import (
    create_model,
    train_model,
    split_data,
)

# --- 1. DEFINE SYNTHETIC DATA FIXTURE ---
@pytest.fixture
def mock_training_data():
    """
    Creates a valid, clean DataFrame that looks exactly like the Titanic dataset.
    We use this instead of loading the real CSV to ensure tests verify LOGIC, not file reading.
    """
    np.random.seed(42)
    n_rows = 50
    data = pd.DataFrame({
        "PassengerId": range(n_rows),
        "Survived": np.random.choice([0, 1], size=n_rows),
        "Pclass": np.random.choice([1, 2, 3], size=n_rows),
        "Name": [f"Person {i}" for i in range(n_rows)],
        "Sex": np.random.choice(["male", "female"], size=n_rows),
        "Age": np.random.uniform(0, 80, size=n_rows),
        "SibSp": np.random.randint(0, 5, size=n_rows),
        "Parch": np.random.randint(0, 5, size=n_rows),
        "Ticket": [f"Ticket{i}" for i in range(n_rows)],
        "Fare": np.random.uniform(10, 500, size=n_rows),
        "Cabin": [None] * n_rows,
        "Embarked": np.random.choice(["C", "S", "Q"], size=n_rows)
    })
    return data

@pytest.mark.unit
class TestModelCreation:
    """Tests for model creation."""
    
    def test_create_model(self):
        """Test that model pipeline is created correctly."""
        model = create_model(n_estimators=10)
        
        assert model is not None
        assert hasattr(model, 'fit')
        assert hasattr(model, 'predict')
    
    @pytest.mark.parametrize("n_estimators", [5, 10, 20, 50])
    def test_create_model_with_different_estimators(self, n_estimators):
        """Test creating models with different numbers of estimators."""
        model = create_model(n_estimators=n_estimators)
        assert model.named_steps['classifier'].n_estimators == n_estimators


@pytest.mark.unit
class TestDataSplitting:
    """Tests for data splitting."""
    
    def test_split_data(self):
        """Test data splitting function."""
        X = pd.DataFrame({'feature1': range(100), 'feature2': range(100, 200)})
        y = pd.Series(range(100))
        
        X_train, X_test, y_train, y_test = split_data(
            X, y, test_size=0.2, random_state=42
        )
        
        assert len(X_train) == 80
        assert len(X_test) == 20
        assert len(y_train) == 80
        assert len(y_test) == 20
    
    def test_split_data_no_overlap(self):
        """Test that train and test sets don't overlap."""
        X = pd.DataFrame({'feature1': range(100)})
        y = pd.Series(range(100))
        
        X_train, X_test, y_train, y_test = split_data(
            X, y, test_size=0.2, random_state=42
        )
        
        train_indices = set(X_train.index)
        test_indices = set(X_test.index)
        
        assert train_indices.isdisjoint(test_indices)
    
    @pytest.mark.parametrize("test_size", [0.1, 0.2, 0.3, 0.4])
    def test_split_data_different_sizes(self, test_size):
        """Test data splitting with different test sizes."""
        X = pd.DataFrame({'feature1': range(100)})
        y = pd.Series(range(100))
        
        X_train, X_test, y_train, y_test = split_data(
            X, y, test_size=test_size, random_state=42
        )
        
        expected_test_size = int(len(X) * test_size)
        assert len(X_test) == expected_test_size
        assert len(y_test) == expected_test_size


@pytest.mark.unit
class TestModelTraining:
    """Tests for model training."""
    
    # NOTE: We use 'mock_training_data' here instead of 'training_data'
    def test_train_model(self, mock_training_data):
        """Test model training."""
        y = mock_training_data["Survived"]
        X = mock_training_data.drop("Survived", axis="columns")
        X = X[["Age", "Fare", "Embarked", "Sex"]]
        
        # Split data
        X_train, X_test, y_train, y_test = split_data(
            X, y, test_size=0.2, random_state=42
        )
        
        # Create and train model
        model = create_model(n_estimators=5)  # Small number for faster tests
        trained_model = train_model(model, X_train, y_train)
        
        assert trained_model is not None
        assert hasattr(trained_model, 'predict')
    
    def test_model_prediction(self, mock_training_data):
        """Test that trained model can make predictions."""
        y = mock_training_data["Survived"]
        X = mock_training_data.drop("Survived", axis="columns")
        X = X[["Age", "Fare", "Embarked", "Sex"]]
        
        X_train, X_test, y_train, y_test = split_data(
            X, y, test_size=0.2, random_state=42
        )
        
        model = create_model(n_estimators=5)
        model = train_model(model, X_train, y_train)
        
        predictions = model.predict(X_test)
        
        assert len(predictions) == len(X_test)
        assert all(pred in [0, 1] for pred in predictions)
    
    def test_model_score(self, mock_training_data):
        """Test that trained model produces scores."""
        y = mock_training_data["Survived"]
        X = mock_training_data.drop("Survived", axis="columns")
        X = X[["Age", "Fare", "Embarked", "Sex"]]
        
        X_train, X_test, y_train, y_test = split_data(
            X, y, test_size=0.2, random_state=42
        )
        
        model = create_model(n_estimators=5)
        model = train_model(model, X_train, y_train)
        
        train_score = model.score(X_train, y_train)
        test_score = model.score(X_test, y_test)
        
        assert 0 <= train_score <= 1
        assert 0 <= test_score <= 1