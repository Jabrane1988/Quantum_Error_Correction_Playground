import numpy as np
import matplotlib.pyplot as plt

from qec.simulate import logical_error_rate_surface_code_mwpm, binomial_ci_approx
from qec.plots import plot_with_errorbars


def main():
    # More distances makes it look "real"
    distances = [3, 5, 7]
    ps = np.array([0.001, 0.002, 0.003, 0.005, 0.008, 0.01, 0.015], dtype=float)

    shots = 4000
    rounds_factor = 3

    plt.figure()
    for d in distances:
        rounds = d * rounds_factor
        pl, lo, hi = [], [], []
        for p in ps:
            pL = logical_error_rate_surface_code_mwpm(
                distance=d, rounds=rounds, p=float(p), shots=shots, basis="x", seed=7
            )
            ci_lo, ci_hi = binomial_ci_approx(pL, shots)
            pl.append(pL); lo.append(ci_lo); hi.append(ci_hi)

        pl = np.array(pl); lo = np.array(lo); hi = np.array(hi)
        plot_with_errorbars(ps, pl, lo, hi, label=f"d={d} (rounds={rounds})")

    plt.xscale("log")
    plt.yscale("log")
    plt.xlabel("Physical error rate p (log)")
    plt.ylabel("Logical error rate P_L (log)")
    plt.title("Surface Code: Threshold-style Scaling (MWPM)")
    plt.legend()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
