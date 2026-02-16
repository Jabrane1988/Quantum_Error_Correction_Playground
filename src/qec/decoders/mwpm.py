from __future__ import annotations
import numpy as np
import pymatching
import stim


class MWPMDecoder:
    """MWPM decoder built from a Stim detector error model via PyMatching."""

    def __init__(self, dem: stim.DetectorErrorModel):
        self.matching = pymatching.Matching.from_detector_error_model(dem)

    def decode(self, det_events: np.ndarray) -> np.ndarray:
        det_events = np.asarray(det_events, dtype=np.uint8)
        return self.matching.decode(det_events).astype(np.uint8)
