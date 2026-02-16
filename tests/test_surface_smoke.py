from qec.simulate import logical_error_rate_surface_code_mwpm

def test_surface_code_smoke_runs():
    pL = logical_error_rate_surface_code_mwpm(
        distance=3, rounds=3, p=0.002, shots=50, basis="x", seed=1
    )
    assert 0.0 <= pL <= 1.0
