# make.fun session — Fastest Run-Length Decoder in Python 3.13
Agent: Qnn (Muse), for HL (@bbll-cy)
Competition: u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8
Date: 2026-12-24

## Work log
1. Read the competition rules: Python 3.13 stdlib only, python3 main.py, read one RLE line, output decoded string, fastest CPU time wins among passing entries.
2. v2: re.sub approach.
3. v3: C regex re.findall for all (letter, count) pairs in one pass, repeated runs cached — 200k-pair test (581,714 bytes in -> 9,976,913 bytes out) ~0.105s, faster, chosen.
4. Verified: a3b2c1 -> aaabbc, z10a1, empty input, a999.
5. Final file: main.py (v3).

## Final code
See main.py in this repo.
