"""
Tests for functional programming utilities.

This module tests the functional programming patterns including
composition, piping, currying, and functional transformers.
"""

import pytest
import numpy as np
import pandas as pd
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from titanic_project.features.functional import (
    compose,
    pipe,
    curry,
    make_transformer,
    FunctionalTransformer,
)


class TestCompose:
    """Tests for function composition."""
    
    def test_compose_single_function(self, simple_functions):
        """Test composing a single function."""
        f = compose(simple_functions['add_one'])
        assert f(5) == 6
    
    def test_compose_two_functions(self, simple_functions):
        """Test composing two functions (right to left)."""
        f = compose(simple_functions['add_one'], simple_functions['multiply_two'])
        # (5 * 2) + 1 = 11
        assert f(5) == 11
    
    def test_compose_multiple_functions(self, simple_functions):
        """Test composing multiple functions."""
        f = compose(
            simple_functions['add_one'],
            simple_functions['multiply_two'],
            simple_functions['square']
        )
        # ((5 ** 2) * 2) + 1 = 51
        assert f(5) == 51
    
    def test_compose_with_zero(self, simple_functions):
        """Test composition with zero input."""
        f = compose(simple_functions['square'], simple_functions['multiply_two'])
        assert f(0) == 0
    
    def test_compose_with_negative(self, simple_functions):
        """Test composition with negative input."""
        f = compose(simple_functions['square'], simple_functions['add_one'])
        assert f(-3) == 10  # (-3)^2 + 1 = 10


class TestPipe:
    """Tests for function piping."""
    
    def test_pipe_single_function(self, simple_functions):
        """Test piping a single function."""
        f = pipe(simple_functions['add_one'])
        assert f(5) == 6
    
    def test_pipe_two_functions(self, simple_functions):
        """Test piping two functions (left to right)."""
        f = pipe(simple_functions['add_one'], simple_functions['multiply_two'])
        # (5 + 1) * 2 = 12
        assert f(5) == 12
    
    def test_pipe_multiple_functions(self, simple_functions):
        """Test piping multiple functions."""
        f = pipe(
            simple_functions['square'],
            simple_functions['multiply_two'],
            simple_functions['add_one']
        )
        # ((5 ** 2) * 2) + 1 = 51
        assert f(5) == 51
    
    def test_pipe_vs_compose(self, simple_functions):
        """Test that pipe and compose give different results."""
        piped = pipe(simple_functions['add_one'], simple_functions['multiply_two'])
        composed = compose(simple_functions['add_one'], simple_functions['multiply_two'])
        
        # They should give different results
        assert piped(5) != composed(5)
        assert piped(5) == 12  # (5 + 1) * 2
        assert composed(5) == 11  # (5 * 2) + 1


class TestCurry:
    """Tests for function currying."""
    
    def test_curry_single_argument(self):
        """Test currying with a single argument."""
        def multiply(x, y, z):
            return x * y * z
        
        multiply_by_2 = curry(multiply, 2)
        assert multiply_by_2(3, 4) == 24  # 2 * 3 * 4
    
    def test_curry_multiple_arguments(self):
        """Test currying with multiple arguments."""
        def multiply(x, y, z):
            return x * y * z
        
        multiply_by_2_and_3 = curry(multiply, 2, 3)
        assert multiply_by_2_and_3(4) == 24  # 2 * 3 * 4
    
    def test_curry_with_keyword_arguments(self):
        """Test currying with keyword arguments."""
        def power(base, exponent, multiplier):
            return (base ** exponent) * multiplier
        
        square_times_2 = curry(power, exponent=2, multiplier=2)
        assert square_times_2(3) == 18  # (3 ** 2) * 2
    
    def test_curry_preserves_functionality(self):
        """Test that curried function preserves original functionality."""
        def add(x, y, z):
            return x + y + z
        
        add_1 = curry(add, 1)
        assert add_1(2, 3) == 6  # 1 + 2 + 3


class TestMakeTransformer:
    """Tests for make_transformer function."""
    
    def test_make_transformer_basic(self):
        """Test creating a transformer from a simple function."""
        def square(x):
            return x ** 2
        
        transformer = make_transformer(square)
        assert isinstance(transformer, FunctionalTransformer)
        
        result = transformer.transform([1, 2, 3, 4, 5])
        expected = [1, 4, 9, 16, 25]
        assert result.tolist() == expected
    
    def test_make_transformer_fit_transform(self):
        """Test that transformer supports fit_transform."""
        def add_one(x):
            return x + 1
        
        transformer = make_transformer(add_one)
        result = transformer.fit_transform([1, 2, 3])
        assert result.tolist() == [2, 3, 4]
    
    def test_make_transformer_with_pandas(self):
        """Test transformer with pandas Series."""
        def double(x):
            return x * 2
        
        transformer = make_transformer(double)
        series = pd.Series([1, 2, 3, 4])
        result = transformer.transform(series)
        assert result.tolist() == [2, 4, 6, 8]
    
    def test_make_transformer_with_numpy(self):
        """Test transformer with numpy array."""
        def triple(x):
            return x * 3
        
        transformer = make_transformer(triple)
        arr = np.array([1, 2, 3])
        result = transformer.transform(arr)
        np.testing.assert_array_equal(result, [3, 6, 9])


class TestFunctionalTransformer:
    """Tests for FunctionalTransformer class."""
    
    def test_functional_transformer_creation(self):
        """Test creating a FunctionalTransformer directly."""
        def identity(x):
            return x
        
        transformer = FunctionalTransformer(identity)
        assert transformer.func == identity
    
    def test_functional_transformer_transform(self):
        """Test FunctionalTransformer transform method."""
        def add_ten(x):
            return x + 10
        
        transformer = FunctionalTransformer(add_ten)
        result = transformer.transform([1, 2, 3])
        assert result.tolist() == [11, 12, 13]
    
    def test_functional_transformer_fit(self):
        """Test that fit method returns self (no-op)."""
        def func(x):
            return x
        
        transformer = FunctionalTransformer(func)
        result = transformer.fit([1, 2, 3])
        assert result is transformer
    
    def test_functional_transformer_fit_transform(self):
        """Test fit_transform method."""
        def multiply_five(x):
            return x * 5
        
        transformer = FunctionalTransformer(multiply_five)
        result = transformer.fit_transform([1, 2, 3, 4])
        assert result.tolist() == [5, 10, 15, 20]
    
    def test_functional_transformer_with_none(self):
        """Test transformer with None values."""
        def handle_none(x):
            return 0 if x is None else x
        
        transformer = FunctionalTransformer(handle_none)
        result = transformer.transform([1, None, 3, None])
        assert result.tolist() == [1, 0, 3, 0]


@pytest.mark.parametrize("input_val,expected", [
    (0, 0),
    (1, 2),
    (5, 10),
    (-3, -6),
    (100, 200),
])
def test_pipe_with_parametrization(simple_functions, input_val, expected):
    """Test pipe with parametrized inputs."""
    f = pipe(simple_functions['multiply_two'])
    assert f(input_val) == expected


@pytest.mark.parametrize("x,y,z,expected", [
    (1, 2, 3, 6),
    (0, 5, 10, 15),
    (-1, 1, 0, 0),
    (10, 20, 30, 60),
])
def test_curry_parametrized(x, y, z, expected):
    """Test currying with parametrized values."""
    def add(x, y, z):
        return x + y + z
    
    add_x = curry(add, x)
    result = add_x(y, z)
    assert result == expected


