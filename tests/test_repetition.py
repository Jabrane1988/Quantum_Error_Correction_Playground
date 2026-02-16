import numpy as np
from qec.codes.repetition import run_bit_flip_round, run_phase_flip_round

def test_bitflip_no_error():
    for b in (0, 1):
        decoded, syn = run_bit_flip_round(b, np.array([0, 0, 0], dtype=np.uint8))
        assert decoded == b
        assert syn == (0, 0)

def test_bitflip_single_error_corrected():
    for b in (0, 1):
        for i in range(3):
            err = np.array([0, 0, 0], dtype=np.uint8)
            err[i] = 1
            decoded, _ = run_bit_flip_round(b, err)
            assert decoded == b

def test_phaseflip_no_error():
    for b in (0, 1):
        decoded, syn = run_phase_flip_round(b, np.array([0, 0, 0], dtype=np.uint8))
        assert decoded == b
        assert syn == (0, 0)

def test_phaseflip_single_error_corrected():
    for b in (0, 1):
        for i in range(3):
            err = np.array([0, 0, 0], dtype=np.uint8)
            err[i] = 1
            decoded, _ = run_phase_flip_round(b, err)
            assert decoded == b
