# Phase 2 results report

Settings for all runs: rings fixed at A, reflector B, rotor order I-II-III.
Timings were measured with Python 3.13 on a 2-core Linux machine and will
differ on other computers.

## Intercept A (no plugboard)

- Ciphertext: `CLLRHUOGSYSDBJNMEBPBEVSGHYBSB`
- Crib: `WETTERVORHERSAGE`
- Valid offsets: 0, 2, 3, 4, 7, 8, 11, 13
- Offset 0: 17,576 keys tested in about 0.85 s, one match: `MCK`
- All valid offsets: 140,608 trials in about 8 s, still only `MCK` at offset 0
- Plaintext: `WETTERVORHERSAGEFOLGTAMMORGEN`

## Intercept B (unknown plugboard)

- Ciphertext: `PBFOFEPATRCLANWUMDYLLECSCMBTU`, crib offset 0
- Test letter: E (degree 5)
- Windows tried: AAA, PRA, ZZZ (78 hypotheses, 77 rejected)
- Surviving stop: window `PRA`, E-N, pairs AT EN RS, fixed B C F H L O U,
  13 edges checked, 3 unchecked
- Check with `CandidateChecker`: pairs AT EN RS give
  `WETTERVORHERSAGEFOLGTAMMORGEN`

## Reflections

- A short crib gives many false positives (`WE` leaves 25 keys at offset 0).
- A stop is only a hypothesis. It has to be verified with a full plugboard
  and the text outside the crib.
- Only three windows were searched for intercept B, so the result is not
  proven to be the only possible key.
