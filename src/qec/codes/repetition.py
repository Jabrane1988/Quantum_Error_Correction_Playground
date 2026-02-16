from __future__ import annotations
import numpy as np
from qec.stabilizers import repetition_syndrome
from qec.decoders.lookup import decode_repetition_lookup

def encode_repetition(logical_bit: int) -> np.ndarray:
    """3-qubit repetition encoding: b -> [b,b,b]."""
    if logical_bit not in (0, 1):
        raise ValueError("logical_bit must be 0 or 1")
    return np.array([logical_bit, logical_bit, logical_bit], dtype=np.uint8)

def apply_bit_flips(bits: np.ndarray, flips: np.ndarray) -> np.ndarray:
    """Apply X errors in toy classical model (XOR)."""
    return (bits ^ flips.astype(np.uint8)).astype(np.uint8)

def decode_majority_vote(bits: np.ndarray) -> int:
    """Decode logical bit by majority vote."""
    return int(np.sum(bits) >= 2)

def run_bit_flip_round(logical_bit: int, x_err: np.ndarray) -> tuple[int, tuple[int, int]]:
    """
    Bit-flip QEC round:
      encode -> apply X errors -> syndrome -> lookup decode -> correct -> majority decode
    """
    state = encode_repetition(logical_bit)
    state_e = apply_bit_flips(state, x_err)

    syn = repetition_syndrome(state_e)
    corr = decode_repetition_lookup(syn)

    state_c = apply_bit_flips(state_e, corr)
    decoded = decode_majority_vote(state_c)
    return decoded, syn

def run_phase_flip_round(logical_bit: int, z_err: np.ndarray) -> tuple[int, tuple[int, int]]:
    """
    Phase-flip repetition code (X-basis repetition) in a toy model.
    We reuse the same repetition mechanics, interpreting z_err as flip events in X basis.
    """
    state = encode_repetition(logical_bit)
    state_e = apply_bit_flips(state, z_err)

    syn = repetition_syndrome(state_e)
    corr = decode_repetition_lookup(syn)

    state_c = apply_bit_flips(state_e, corr)
    decoded = decode_majority_vote(state_c)
    return decoded, syn
