import numpy as np
import matplotlib.pyplot as plt
from qec.simulate import logical_error_rate_surface_code_mwpm

def main():
    distances = [3, 5]
    ps = np.array([0.001, 0.002, 0.003, 0.005, 0.008, 0.01], dtype=float)

    shots = 2000
    rounds_factor = 3

    plt.figure()
    for d in distances:
        rounds = d * rounds_factor
        pl = []
        for p in ps:
            pl.append(logical_error_rate_surface_code_mwpm(
                distance=d, rounds=rounds, p=float(p), shots=shots, basis="x", seed=123
            ))
        plt.plot(ps, pl, marker="o", label=f"Surface code MWPM (d={d}, rounds={rounds})")

    plt.xlabel("Physical error rate p")
    plt.ylabel("Logical error rate P_L")
    plt.title("Surface Code Toy Model: Logical vs Physical Error Rate (MWPM)")
    plt.legend()
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
