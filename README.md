# QEC Playground

A compact Quantum Error Correction (QEC) playground implementing:

- 3-qubit repetition codes: **bit-flip** and **phase-flip**
- syndrome extraction simulation
- decoding (lookup decoder)
- logical error rate vs physical error rate plots
- **surface code toy model** using **Stim** detectors and **MWPM decoding** via **PyMatching** (high signal)

---

## Install

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -e .
