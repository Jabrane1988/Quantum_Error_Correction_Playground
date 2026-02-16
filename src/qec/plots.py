from __future__ import annotations
import numpy as np
import matplotlib.pyplot as plt


def plot_logical_vs_physical(ps: np.ndarray, plog: np.ndarray, label: str, baseline: bool = True) -> None:
    plt.plot(ps, plog, marker="o", label=label)
    if baseline:
        plt.plot(ps, ps, "--", label="Unencoded baseline (P_L = p)")


def plot_with_errorbars(ps: np.ndarray, plog: np.ndarray, lo: np.ndarray, hi: np.ndarray, label: str) -> None:
    yerr = np.vstack([plog - lo, hi - plog])
    plt.errorbar(ps, plog, yerr=yerr, marker="o", linestyle="-", capsize=3, label=label)
