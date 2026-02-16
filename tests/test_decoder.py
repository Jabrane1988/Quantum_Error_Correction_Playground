import numpy as np
import pytest
from qec.decoders.lookup import decode_repetition_lookup

def test_lookup_decoder_outputs_valid_mask():
    for syn in [(0,0), (1,0), (1,1), (0,1)]:
        corr = decode_repetition_lookup(syn)
        assert corr.shape == (3,)
        assert set(np.unique(corr)).issubset({0, 1})

def test_lookup_decoder_rejects_invalid_syndrome():
    with pytest.raises(ValueError):
        decode_repetition_lookup((2, 0))  # invalid
