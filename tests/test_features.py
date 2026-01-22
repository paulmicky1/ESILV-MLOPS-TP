"""Tests for feature engineering functions."""

import pytest
import pandas as pd
import numpy as np
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from titanic_project.features.build_features import create_preprocessor


@pytest.mark.unit
class TestPreprocessor:
    """Tests for preprocessor creation and usage."""
    
    def test_create_preprocessor(self):
        """Test that preprocessor is created correctly."""
        preprocessor = create_preprocessor()
        
        assert preprocessor is not None
        assert hasattr(preprocessor, 'transform')
        assert hasattr(preprocessor, 'fit')
    
    def test_preprocessor_fit_transform(self, sample_data_with_missing):
        """Test that preprocessor can fit and transform data."""
        preprocessor = create_preprocessor()
        transformed = preprocessor.fit_transform(sample_data_with_missing)
        
        assert transformed is not None
        assert not np.isnan(transformed).any(), "Preprocessor should handle missing values"
    
    def test_preprocessor_custom_features(self, numeric_features, categorical_features):
        """Test preprocessor with custom feature lists."""
        preprocessor = create_preprocessor(
            numeric_features=numeric_features,
            categorical_features=categorical_features
        )
        
        assert preprocessor is not None
    
    def test_preprocessor_handles_missing_values(self, sample_data_with_missing):
        """Test that preprocessor handles missing values correctly."""
        preprocessor = create_preprocessor()
        transformed = preprocessor.fit_transform(sample_data_with_missing)
        
        # Should not have NaN values after transformation
        assert not np.isnan(transformed).any()
    
    def test_preprocessor_output_shape(self, sample_data_with_missing):
        """Test that preprocessor output has correct shape."""
        preprocessor = create_preprocessor()
        transformed = preprocessor.fit_transform(sample_data_with_missing)
        
        assert transformed.shape[0] == len(sample_data_with_missing)
    
    @pytest.mark.parametrize("test_size", [0.1, 0.2, 0.3])
    def test_preprocessor_consistency(self, sample_data_with_missing, test_size):
        """Test that preprocessor produces consistent results."""
        preprocessor1 = create_preprocessor()
        preprocessor2 = create_preprocessor()
        
        # Fit both on same data
        transformed1 = preprocessor1.fit_transform(sample_data_with_missing)
        transformed2 = preprocessor2.fit_transform(sample_data_with_missing)
        
        # Results should be the same
        np.testing.assert_array_almost_equal(transformed1, transformed2)




