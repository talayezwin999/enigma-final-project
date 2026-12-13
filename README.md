# Enigma Final Project

Text-based simulation of a three-rotor Enigma I (rotors I, II, III and
reflector B), in Python 3.10+ with the standard library only.

## Phase 1: Enigma simulator

```bash
python enigma.py                                   # interactive program
python -m doctest -v enigma_starter_simplified.py
python -m unittest -v test_enigma_public_simplified.py
python -m unittest -v test_enigma_student.py
```

| File | Purpose |
|---|---|
| `enigma_starter_simplified.py` | Completed TODOs 1-8 (imported by the tests and phase 2) |
| `enigma.py` | The same program under the submission name asked for in the handout |
| `classical_ciphers.py` | Part A: Caesar, substitution and Vigenere |
| `test_enigma_student.py` | Additional tests |

## Limitations

- All ring settings are fixed at A.
- Only rotors I-III and reflector B are available.
- Spaces, digits and punctuation are discarded.
- This is a teaching model of a historical cipher, not secure encryption.

## Phase 2: Bombe-inspired simulator

```bash
python -m doctest -v bombe_starter_simplified.py
python -m unittest -v test_bombe_public_simplified.py
python -m unittest -v test_bombe_student.py
python bombe_starter_simplified.py
```

Results for both classroom intercepts are in `PHASE2_REPORT.md`.
A partial Bombe stop is a hypothesis, not a proven complete key.
