"""
Tests for custom transformers using functional programming patterns.

This module tests the custom transformers including TitleExtractor,
CabinIndicator, and FamilySizeCalculator.
"""

import pytest
import pandas as pd
import numpy as np
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from titanic_project.features.custom_transformers import (
    extract_title,
    has_cabin,
    family_size,
    TitleExtractor,
    CabinIndicator,
    FamilySizeCalculator,
)


class TestExtractTitle:
    """Tests for extract_title pure function."""
    
    def test_extract_title_mr(self, sample_names):
        """Test extracting 'Mr' title."""
        assert extract_title("Braund, Mr. Owen Harris") == "Mr"
    
    def test_extract_title_mrs(self, sample_names):
        """Test extracting 'Mrs' title."""
        assert extract_title("Cumings, Mrs. John Bradley") == "Mrs"
    
    def test_extract_title_miss(self, sample_names):
        """Test extracting 'Miss' title."""
        assert extract_title("Heikkinen, Miss. Laina") == "Miss"
    
    def test_extract_title_master(self, sample_names):
        """Test extracting 'Master' title."""
        assert extract_title("Palsson, Master. Gosta Leonard") == "Master"
    
    def test_extract_title_with_none(self):
        """Test extracting title from None."""
        assert extract_title(None) == "Unknown"
    
    def test_extract_title_with_nan(self):
        """Test extracting title from NaN."""
        assert extract_title(np.nan) == "Unknown"
    
    def test_extract_title_malformed(self):
        """Test extracting title from malformed name."""
        assert extract_title("No comma here") == "Unknown"
    
    def test_extract_title_empty_string(self):
        """Test extracting title from empty string."""
        assert extract_title("") == "Unknown"
    
    @pytest.mark.parametrize("name,expected", [
        ("Braund, Mr. Owen Harris", "Mr"),
        ("Cumings, Mrs. John Bradley", "Mrs"),
        ("Heikkinen, Miss. Laina", "Miss"),
        ("Palsson, Master. Gosta Leonard", "Master"),
        ("Johnson, Dr. Oscar W", "Dr"),
        ("Smith, Rev. John", "Rev"),
    ])
    def test_extract_title_parametrized(self, name, expected):
        """Test title extraction with parametrized inputs."""
        assert extract_title(name) == expected


class TestHasCabin:
    """Tests for has_cabin pure function."""
    
    def test_has_cabin_with_value(self, sample_cabins):
        """Test has_cabin with actual cabin value."""
        assert has_cabin("C85") == 1
        assert has_cabin("E46") == 1
        assert has_cabin("C123") == 1
    
    def test_has_cabin_with_none(self, sample_cabins):
        """Test has_cabin with None."""
        assert has_cabin(None) == 0
    
    def test_has_cabin_with_empty_string(self, sample_cabins):
        """Test has_cabin with empty string."""
        assert has_cabin("") == 0
    
    def test_has_cabin_with_nan(self, sample_cabins):
        """Test has_cabin with NaN."""
        assert has_cabin(np.nan) == 0
    
    @pytest.mark.parametrize("cabin,expected", [
        ("C85", 1),
        (None, 0),
        ("", 0),
        (np.nan, 0),
        ("A23", 1),
        ("   ", 0),  # Whitespace only
    ])
    def test_has_cabin_parametrized(self, cabin, expected):
        """Test has_cabin with parametrized inputs."""
        assert has_cabin(cabin) == expected


class TestFamilySize:
    """Tests for family_size pure function."""
    
    def test_family_size_alone(self, sample_family_data):
        """Test family size for passenger alone."""
        assert family_size(0, 0) == 1  # Just the passenger
    
    def test_family_size_with_siblings(self, sample_family_data):
        """Test family size with siblings."""
        assert family_size(1, 0) == 2  # Passenger + 1 sibling
        assert family_size(3, 0) == 4  # Passenger + 3 siblings
    
    def test_family_size_with_parents(self, sample_family_data):
        """Test family size with parents/children."""
        assert family_size(0, 2) == 3  # Passenger + 2 parents/children
        assert family_size(0, 1) == 2  # Passenger + 1 parent/child
    
    def test_family_size_with_both(self, sample_family_data):
        """Test family size with both siblings and parents."""
        assert family_size(1, 2) == 4  # Passenger + 1 sibling + 2 parents
    
    @pytest.mark.parametrize("sibsp,parch,expected", [
        (0, 0, 1),  # Alone
        (1, 0, 2),  # 1 sibling
        (0, 1, 2),  # 1 parent/child
        (1, 1, 3),  # 1 sibling + 1 parent/child
        (2, 3, 6),  # 2 siblings + 3 parents/children
    ])
    def test_family_size_parametrized(self, sibsp, parch, expected):
        """Test family_size with parametrized inputs."""
        assert family_size(sibsp, parch) == expected


class TestTitleExtractor:
    """Tests for TitleExtractor transformer class."""
    
    def test_title_extractor_creation(self):
        """Test creating TitleExtractor."""
        extractor = TitleExtractor()
        assert extractor is not None
    
    def test_title_extractor_fit(self, sample_data):
        """Test TitleExtractor fit method."""
        extractor = TitleExtractor()
        result = extractor.fit(sample_data)
        assert result is extractor
    
    def test_title_extractor_transform(self, sample_data):
        """Test TitleExtractor transform method."""
        extractor = TitleExtractor()
        extractor.fit(sample_data)
        titles = extractor.transform(sample_data)
        
        assert isinstance(titles, pd.Series)
        assert len(titles) == len(sample_data)
        assert "Mr" in titles.values
        assert "Mrs" in titles.values
    
    def test_title_extractor_fit_transform(self, sample_data):
        """Test TitleExtractor fit_transform method."""
        extractor = TitleExtractor()
        titles = extractor.fit_transform(sample_data)
        
        assert isinstance(titles, pd.Series)
        assert len(titles) == len(sample_data)


class TestCabinIndicator:
    """Tests for CabinIndicator transformer class."""
    
    def test_cabin_indicator_creation(self):
        """Test creating CabinIndicator."""
        indicator = CabinIndicator()
        assert indicator is not None
    
    def test_cabin_indicator_fit(self, sample_data):
        """Test CabinIndicator fit method."""
        indicator = CabinIndicator()
        result = indicator.fit(sample_data)
        assert result is indicator
    
    def test_cabin_indicator_transform(self, sample_data):
        """Test CabinIndicator transform method."""
        indicator = CabinIndicator()
        indicator.fit(sample_data)
        cabins = indicator.transform(sample_data)
        
        assert isinstance(cabins, pd.Series)
        assert len(cabins) == len(sample_data)
        assert all(val in [0, 1] for val in cabins.values)
    
    def test_cabin_indicator_fit_transform(self, sample_data):
        """Test CabinIndicator fit_transform method."""
        indicator = CabinIndicator()
        cabins = indicator.fit_transform(sample_data)
        
        assert isinstance(cabins, pd.Series)
        assert len(cabins) == len(sample_data)
        assert all(val in [0, 1] for val in cabins.values)


class TestFamilySizeCalculator:
    """Tests for FamilySizeCalculator transformer class."""
    
    def test_family_size_calculator_creation(self):
        """Test creating FamilySizeCalculator."""
        calculator = FamilySizeCalculator()
        assert calculator is not None
    
    def test_family_size_calculator_fit(self, sample_data):
        """Test FamilySizeCalculator fit method."""
        calculator = FamilySizeCalculator()
        result = calculator.fit(sample_data)
        assert result is calculator
    
    def test_family_size_calculator_transform(self, sample_data):
        """Test FamilySizeCalculator transform method."""
        calculator = FamilySizeCalculator()
        calculator.fit(sample_data)
        family_sizes = calculator.transform(sample_data)
        
        assert isinstance(family_sizes, pd.Series)
        assert len(family_sizes) == len(sample_data)
        assert all(size >= 1 for size in family_sizes.values)
    
    def test_family_size_calculator_fit_transform(self, sample_data):
        """Test FamilySizeCalculator fit_transform method."""
        calculator = FamilySizeCalculator()
        family_sizes = calculator.fit_transform(sample_data)
        
        assert isinstance(family_sizes, pd.Series)
        assert len(family_sizes) == len(sample_data)
        assert all(size >= 1 for size in family_sizes.values)
    
    def test_family_size_calculator_values(self, sample_data):
        """Test that family sizes are calculated correctly."""
        calculator = FamilySizeCalculator()
        family_sizes = calculator.fit_transform(sample_data)
        
        # Check that sizes match expected calculations
        for idx, row in sample_data.iterrows():
            expected = 1 + row['SibSp'] + row['Parch']
            assert family_sizes.iloc[idx] == expected


