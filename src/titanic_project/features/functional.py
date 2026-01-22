from typing import Callable, List, Union, Any
import numpy as np
import pandas as pd
from functools import reduce, partial
from sklearn.base import BaseEstimator, TransformerMixin

def compose(*functions: Callable) -> Callable:
    """
    Composes multiple functions into a single function.
    Returns a function that applies the functions in right-to-left order.
    compose(f, g)(x) == f(g(x))
    """
    def composed_func(x: Any) -> Any:
        # FIXED: Use reversed() to apply functions Right-to-Left (Mathematical composition)
        result = x
        for func in reversed(functions):
            result = func(result)
        return result
    return composed_func

def pipe(*functions: Callable) -> Callable:
    """
    Composes functions in left-to-right order.
    pipe(f, g)(x) == g(f(x))
    """
    def piped_func(x: Any) -> Any:
        # Apply functions Left-to-Right
        result = x
        for func in functions:
            result = func(result)
        return result
    return piped_func

def curry(func: Callable, *args, **kwargs) -> Callable:
    """
    Partially applies arguments to a function.
    """
    return partial(func, *args, **kwargs)

class FunctionalTransformer(BaseEstimator, TransformerMixin):
    """
    A transformer that applies a callable to the input data.
    """
    
    def __init__(self, func: Callable):
        self.func = func

    def fit(self, X: Union[pd.DataFrame, pd.Series, np.ndarray, List], y: Any = None) -> 'FunctionalTransformer':
        return self

    def transform(self, X: Union[pd.DataFrame, pd.Series, np.ndarray, List]) -> Union[pd.DataFrame, pd.Series, np.ndarray]:
        # 1. Handle Lists: Convert to Series with object dtype to PRESERVE None values 
        # (This prevents None from turning into NaN, which breaks "is None" checks)
        if isinstance(X, list):
            X = pd.Series(X, dtype=object)
            
        # 2. Apply Function
        # Try applying the function directly (Vectorized - Fast)
        try:
            return self.func(X)
        except Exception:
            # If vectorized fails (e.g. "if x is None"), fallback to element-wise apply
            if isinstance(X, (pd.Series, pd.DataFrame)):
                return X.apply(self.func)
            return self.func(X)

    def fit_transform(self, X: Union[pd.DataFrame, pd.Series, np.ndarray, List], y: Any = None) -> Union[pd.DataFrame, pd.Series, np.ndarray]:
        return self.fit(X, y).transform(X)

def make_transformer(func: Callable) -> FunctionalTransformer:
    return FunctionalTransformer(func)
