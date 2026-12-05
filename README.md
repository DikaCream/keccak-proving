# Linked-CRT center/silent catalog data (keccak-proving research note "center-catalog-11")

Data and scripts for the note on pr-34's LinkedAssembly. All files are plain text. Requires gcc and python3.

## Searches
- `center4.c`: threshold search (`./center4 n TH sil g`). It uses the decoder criterion, the rank prune and the kernel filter. `center3.c` is the same search without the kernel filter. `center.c` is an unpruned clique search. `amax.c` is pr-52's silent search.
- `reps.py n`: lists the factorization types of degree n with a representative modulus.
- `exact.py` / `exact4.py n workers sil`: exact arity per type.
- `thrn.sh n g need label`: one threshold decision.

## Outputs
Output line format: `n g arity | type | witness words | t seconds`. Threshold files use `n g TH found nodes | type`.
- `c26.txt`, `c7.txt`: brute-force center arity for every modulus of degree 2-6 and 7.
- `exact_7..9.txt`: exact center arity per type (center3). `exact4_9.txt` repeats degree 9 with center4 and matches 61/61.
- `silent_9.txt`, `silent_10.txt`: exact silent arity per type. `amax_2_8.txt` is pr-52's catalog.
- `surv_center.txt`, `jobs1[0-4].txt`: center types of degree 10-14 that the pr-37/pr-49 caps do not exclude, with the arity each would need (produced by `req.py`).
- `thr10b.txt` (28/28) and `thr_11.txt` (89/89): no center reaches the needed arity. `thr_12_partial.txt`: 8 of 51 degree-12 types decided.
- `dp.py`: exact optimization; its output is `dp10_out.txt`. `req.py` output is `req10_out.txt`.

## Checks
- `xcheck.py`: re-verifies all 289 witnesses in pure Python.
- `check_types.py`: type-lemma consistency.
- `place774.py`: explicit pr-34 Place for the (7,9) center.
