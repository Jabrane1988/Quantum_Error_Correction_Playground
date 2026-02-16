from __future__ import annotations
import numpy as np

def repetition_syndrome(bits: np.ndarray) -> tuple[int, int]:
    """
    Syndrome bits for 3-qubit repetition code with stabilizers:
      Z1Z2 and Z2Z3.

    In a classical bit model, a '1' syndrome indicates mismatch.
    """
    if bits.shape != (3,):
        raise ValueError("repetition_syndrome expects shape (3,)")

    s1 = int(bits[0] ^ bits[1])
    s2 = int(bits[1] ^ bits[2])
    return s1, s2
