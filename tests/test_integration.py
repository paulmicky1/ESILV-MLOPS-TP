"""
Integration tests for the complete ML pipeline.

This module tests the integration of multiple components working together.
"""

import pytest
import pandas as pd
import numpy as np
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from titanic_project.data.load_data import load_training_data
from titanic_project.models.train_model import (
    create_model,
    train_model,
    split_data,
    evaluate_model,
)
from titanic_project.features.functional_pipeline import (
    build_pipeline,
    create_pipeline_factory,
)
from titanic_project.features.custom_transformers import (
    TitleExtractor,
    CabinIndicator,
    FamilySizeCalculator,
)


@pytest.mark.integration
class TestDataPipeline:
    """Integration tests for data loading and processing."""
    
    def test_load_and_explore_data(self, training_data):
        """Test loading and basic exploration of training data."""
        assert isinstance(training_data, pd.DataFrame)
        assert len(training_data) > 0
        assert "Survived" in training_data.columns
        assert "Name" in training_data.columns
    
    def test_data_preparation_for_training(self, training_data):
        """Test preparing data for model training."""
        y = training_data["Survived"].dropna()
        X = training_data.drop("Survived", axis="columns")
        X = X.loc[y.index]
        
        assert len(X) == len(y)
        assert "Survived" not in X.columns


@pytest.mark.integration
class TestFeatureEngineeringPipeline:
    """Integration tests for feature engineering."""
    
    def test_custom_transformers_pipeline(self, training_data):
        """Test applying multiple custom transformers."""
        title_extractor = TitleExtractor()
        cabin_indicator = CabinIndicator()
        family_calculator = FamilySizeCalculator()
        
        titles = title_extractor.fit_transform(training_data)
        cabins = cabin_indicator.fit_transform(training_data)
        family_sizes = family_calculator.fit_transform(training_data)
        
        assert len(titles) == len(training_data)
        assert len(cabins) == len(training_data)
        assert len(family_sizes) == len(training_data)
    
    def test_feature_engineering_with_missing_data(self, training_data):
        """Test feature engineering handles missing data correctly."""
        title_extractor = TitleExtractor()
        titles = title_extractor.fit_transform(training_data)
        
        # Should not have NaN values (should be "Unknown")
        assert titles.notna().all()


@pytest.mark.integration
class TestModelPipeline:
    """Integration tests for model training pipeline."""
    
    def test_complete_training_pipeline(self, training_data):
        """Test complete model training pipeline."""
        # Prepare data
        y = training_data["Survived"].dropna()
        X = training_data.drop("Survived", axis="columns")
        X = X.loc[y.index]
        
        # Split data
        X_train, X_test, y_train, y_test = split_data(
            X, y, test_size=0.2, random_state=42
        )
        
        # Create and train model
        model = create_model(n_estimators=10)
        trained_model = train_model(model, X_train, y_train)
        
        # Make predictions
        predictions = trained_model.predict(X_test)
        
        assert len(predictions) == len(X_test)
        assert all(pred in [0, 1] for pred in predictions)
    
    def test_model_evaluation(self, training_data):
        """Test model evaluation metrics."""
        # Prepare data
        y = training_data["Survived"].dropna()
        X = training_data.drop("Survived", axis="columns")
        X = X.loc[y.index]
        
        # Split data
        X_train, X_test, y_train, y_test = split_data(
            X, y, test_size=0.2, random_state=42
        )
        
        # Create and train model
        model = create_model(n_estimators=10)
        model = train_model(model, X_train, y_train)
        
        # Evaluate (should not raise exceptions)
        evaluate_model(model, X_test, y_test, X_train, y_train)
    
    def test_model_score(self, training_data):
        """Test that model produces reasonable scores."""
        # Prepare data
        y = training_data["Survived"].dropna()
        X = training_data.drop("Survived", axis="columns")
        X = X.loc[y.index]
        
        # Split data
        X_train, X_test, y_train, y_test = split_data(
            X, y, test_size=0.2, random_state=42
        )
        
        # Create and train model
        model = create_model(n_estimators=10)
        model = train_model(model, X_train, y_train)
        
        # Get scores
        train_score = model.score(X_train, y_train)
        test_score = model.score(X_test, y_test)
        
        assert 0 <= train_score <= 1
        assert 0 <= test_score <= 1
        assert train_score > 0.5  # Should be better than random


@pytest.mark.integration
class TestFunctionalPipeline:
    """Integration tests for functional pipeline builder."""
    
    def test_build_pipeline(self, training_data):
        """Test building pipeline using functional builder."""
        numeric_features = ["Age", "Fare"]
        categorical_features = ["Embarked", "Sex"]
        
        pipeline = build_pipeline(
            numeric_features=numeric_features,
            categorical_features=categorical_features,
            n_estimators=10
        )
        
        assert pipeline is not None
        assert hasattr(pipeline, 'fit')
        assert hasattr(pipeline, 'predict')
    
    def test_pipeline_factory(self, training_data):
        """Test pipeline factory pattern."""
        numeric_features = ["Age", "Fare"]
        categorical_features = ["Embarked", "Sex"]
        
        factory = create_pipeline_factory(
            numeric_features=numeric_features,
            categorical_features=categorical_features
        )
        
        # Create multiple pipelines
        pipeline_10 = factory(10)
        pipeline_50 = factory(50)
        pipeline_100 = factory(100)
        
        assert pipeline_10.named_steps['classifier'].n_estimators == 10
        assert pipeline_50.named_steps['classifier'].n_estimators == 50
        assert pipeline_100.named_steps['classifier'].n_estimators == 100
    
    def test_functional_pipeline_training(self, training_data):
        """Test training a pipeline built with functional builder."""
        # Prepare data
        y = training_data["Survived"].dropna()
        X = training_data.drop("Survived", axis="columns")
        X = X.loc[y.index]
        
        # Split data
        X_train, X_test, y_train, y_test = split_data(
            X, y, test_size=0.2, random_state=42
        )
        
        # Build and train pipeline
        pipeline = build_pipeline(
            numeric_features=["Age", "Fare"],
            categorical_features=["Embarked", "Sex"],
            n_estimators=10
        )
        
        pipeline.fit(X_train, y_train)
        predictions = pipeline.predict(X_test)
        
        assert len(predictions) == len(X_test)
        assert all(pred in [0, 1] for pred in predictions)


@pytest.mark.integration
@pytest.mark.slow
class TestEndToEndPipeline:
    """End-to-end integration tests (marked as slow)."""
    
    def test_complete_ml_workflow(self, training_data):
        """Test complete ML workflow from data loading to prediction."""
        # 1. Load data
        assert isinstance(training_data, pd.DataFrame)
        
        # 2. Prepare data
        y = training_data["Survived"].dropna()
        X = training_data.drop("Survived", axis="columns")
        X = X.loc[y.index]
        
        # 3. Split data
        X_train, X_test, y_train, y_test = split_data(
            X, y, test_size=0.2, random_state=42
        )
        
        # 4. Create pipeline
        pipeline = build_pipeline(
            numeric_features=["Age", "Fare"],
            categorical_features=["Embarked", "Sex"],
            n_estimators=20
        )
        
        # 5. Train model
        pipeline.fit(X_train, y_train)
        
        # 6. Evaluate model
        train_score = pipeline.score(X_train, y_train)
        test_score = pipeline.score(X_test, y_test)
        
        # 7. Make predictions
        predictions = pipeline.predict(X_test)
        
        # Assertions
        assert train_score > 0.5
        assert test_score > 0.3  # At least better than worst case
        assert len(predictions) == len(X_test)
        assert all(pred in [0, 1] for pred in predictions)


