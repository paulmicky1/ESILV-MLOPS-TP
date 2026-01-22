"""Tests for visualization functions."""

import pytest
import pandas as pd
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from titanic_project.visualization.plot import (
    plot_pclass_analysis,
    plot_age_distribution,
)
from titanic_project.data.load_data import load_training_data


@pytest.mark.unit
class TestVisualization:
    """Tests for visualization functions."""
    
    def test_plot_pclass_analysis(self, training_data):
        """Test that pclass analysis plot is created."""
        fig = plot_pclass_analysis(training_data)
        
        assert fig is not None
    
    def test_plot_pclass_analysis_with_save(self, training_data, tmp_path):
        """Test that pclass analysis plot can be saved."""
        save_path = tmp_path / "pclass_analysis.png"
        fig = plot_pclass_analysis(training_data, save_path=str(save_path))
        
        assert fig is not None
        assert save_path.exists()
    
    def test_plot_age_distribution(self, training_data):
        """Test that age distribution plot is created."""
        fig = plot_age_distribution(training_data)
        
        assert fig is not None
    
    def test_plot_age_distribution_with_save(self, training_data, tmp_path):
        """Test that age distribution plot can be saved."""
        save_path = tmp_path / "age_distribution.png"
        fig = plot_age_distribution(training_data, save_path=str(save_path))
        
        assert fig is not None
        assert save_path.exists()
    
    def test_plot_with_sample_data(self, sample_data):
        """Test plots with sample data."""
        fig1 = plot_pclass_analysis(sample_data)
        fig2 = plot_age_distribution(sample_data)
        
        assert fig1 is not None
        assert fig2 is not None




