# Shor-QFT: Small-Instance Period Finding with QFT

Educational quantum phase estimation for modular multiplication, followed by continued-fraction postprocessing.

> **Scope:** modular multiplication is represented by a dense matrix and generic `UnitaryGate`. This demonstrates the mathematics for small composites; it is not a scalable reversible-arithmetic implementation.

## Install

Python 3.10+ is recommended.

```bash
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
```

## Run N=15

```bash
python src/shor_qft.py --a 7 --N 15 --t 8 --shots 4096 --seed 1234
```

The circuit prepares the function register in |1>, applies controlled powers of modular multiplication, performs the inverse QFT, and measures the phase register. Postprocessing examines outcomes, validates candidate orders using modular exponentiation, then attempts factor extraction.

The algorithm is probabilistic. A run may not return factors; try another coprime base or increase shots.

## Tests

```bash
pytest -q
```

## Limitations

- Dense matrices scale exponentially in function-register qubits.
- Generic unitary synthesis is not an efficient modular-arithmetic circuit.
- Candidate-multiple search is intended for small educational examples.
- The example uses an ideal local Aer simulator, not noisy hardware.
