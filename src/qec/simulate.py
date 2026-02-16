from __future__ import annotations
import functools
import numpy as np

from qec.channels import x_channel, z_channel
from qec.codes.repetition import run_bit_flip_round, run_phase_flip_round

from qec.codes.surface_toy import make_rotated_surface_memory_circuit
from qec.decoders.mwpm import MWPMDecoder


def logical_error_rate_repetition(
    *,
    p: float,
    shots: int,
    mode: str = "bit",
    seed: int = 0,
) -> float:
    if mode not in ("bit", "phase"):
        raise ValueError("mode must be 'bit' or 'phase'")

    rng = np.random.default_rng(seed)
    fails = 0
    for _ in range(shots):
        logical = int(rng.integers(0, 2))
        if mode == "bit":
            err = x_channel(rng, 3, p).astype(np.uint8)
            decoded, _ = run_bit_flip_round(logical, err)
        else:
            err = z_channel(rng, 3, p).astype(np.uint8)
            decoded, _ = run_phase_flip_round(logical, err)
        fails += int(decoded != logical)
    return fails / shots


@functools.lru_cache(maxsize=64)
def _cached_decoder(distance: int, rounds: int, p: float, basis: str) -> tuple:
    """
    Cache heavy objects: circuit, sampler, decoder.
    Keyed by (distance, rounds, p, basis).
    """
    circuit = make_rotated_surface_memory_circuit(distance=distance, rounds=rounds, p=p, basis=basis)
    dem = circuit.detector_error_model(decompose_errors=True)
    decoder = MWPMDecoder(dem)
    sampler = circuit.compile_detector_sampler()
    return circuit, sampler, decoder


def logical_error_rate_surface_code_mwpm(
    *,
    distance: int,
    rounds: int,
    p: float,
    shots: int,
    basis: str = "x",
    seed: int = 0,
) -> float:
    if basis not in ("x", "z"):
        raise ValueError("basis must be 'x' or 'z'")

    # Cached circuit/sampler/decoder; seed controls sampling randomness
    circuit, sampler, decoder = _cached_decoder(distance, rounds, p, basis)

    # Recompile sampler with seed if user provided seed
    sampler = circuit.compile_detector_sampler(seed=seed)

    dets, obs = sampler.sample(shots, separate_observables=True)

    fails = 0
    for i in range(shots):
        pred_obs = decoder.decode(dets[i])
        actual_obs = obs[i].astype(np.uint8)
        fails += int(np.any(pred_obs ^ actual_obs))
    return fails / shots


def binomial_ci_approx(p_hat: float, n: int, z: float = 1.96) -> tuple[float, float]:
    """
    Normal approximation CI for binomial proportion (good enough for plots).
    Returns (lo, hi).
    """
    if n <= 0:
        return (0.0, 1.0)
    se = (p_hat * (1 - p_hat) / n) ** 0.5
    lo = max(0.0, p_hat - z * se)
    hi = min(1.0, p_hat + z * se)
    return lo, hi
