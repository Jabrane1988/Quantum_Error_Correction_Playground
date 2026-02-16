from __future__ import annotations
import numpy as np

def bernoulli_errors(rng: np.random.Generator, n: int, p: float) -> np.ndarray:
    """
    Returns boolean mask of length n where True means an error occurred.
    """
    if not (0.0 <= p <= 1.0):
        raise ValueError("p must be in [0,1]")
    return rng.random(n) < p

def x_channel(rng: np.random.Generator, n: int, p: float) -> np.ndarray:
    """i.i.d. X (bit-flip) errors."""
    return bernoulli_errors(rng, n, p)

def z_channel(rng: np.random.Generator, n: int, p: float) -> np.ndarray:
    """i.i.d. Z (phase-flip) errors."""
    return bernoulli_errors(rng, n, p)
