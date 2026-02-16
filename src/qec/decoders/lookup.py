from __future__ import annotations
import numpy as np

def decode_repetition_lookup(syn: tuple[int, int]) -> np.ndarray:
    """
    Lookup decoder for 3-qubit repetition code.
    Returns correction mask flips: [c0,c1,c2] where 1 means apply X.
    """
    s1, s2 = syn
    if (s1, s2) == (0, 0):
        return np.array([0, 0, 0], dtype=np.uint8)
    if (s1, s2) == (1, 0):
        return np.array([1, 0, 0], dtype=np.uint8)
    if (s1, s2) == (1, 1):
        return np.array([0, 1, 0], dtype=np.uint8)
    if (s1, s2) == (0, 1):
        return np.array([0, 0, 1], dtype=np.uint8)
    raise ValueError(f"Invalid syndrome {syn}")
