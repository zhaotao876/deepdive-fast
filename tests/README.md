# Test suite

These scripts verify the correctness of the modifications made in this fork.
They were added in 2026 by zhaotao876.

Every script is standalone: it stubs out tensorflow/keras (which are only
needed for the model training parts) and exits with a non-zero status if any
check fails, so they can be chained in a CI job.

| Script | What it checks |
|---|---|
| `verify_numba_modules.py` | the PRNG implementation, the statistical equivalence of the numba paths against the pure-numpy paths, the reproducibility of the accelerated path, and that the numpy fallback works when numba is absent |
| `verify_numba_fast.py` | the determinism of both paths, a Welch t-test over the summary statistics of the numpy and numba paths, plus a wall-clock benchmark |
| `verify_xoshiro.py` | the statistical quality of the xoshiro256\*\* generator (chi-square, autocorrelation, runs test), seed independence and the birth/death split of the kernel |
| `verify_memory_optimizations.py` | the memory refactors are **bit-for-bit identical** to the original implementations, and the streamed numba fossil summary is internally consistent (`n_localities_w_fossils` included) |
| `verify_step0.py` | A/B check of the two step-0 optimisations against the original implementations |
| `verify_step0_e2e.py` | the same, end to end over a full simulation |
| `verify_config_options.py` | the `use_numba` option is parsed correctly from an `.ini` file, and both values give a working simulator |
| `bench_final.py` | wall-clock benchmark of the two implementations, work-normalised |
| `measure_memory.py`, `attribute_memory.py` | peak-memory measurement and attribution for the fossil simulation |

Run them from the repository root, for example:

```bash
python tests/verify_numba_modules.py
python tests/verify_memory_optimizations.py
```

`tests/run_all.py` runs the whole suite and prints a single summary:

```bash
python tests/run_all.py                 # the quick suite (~4 min)
python tests/run_all.py --all           # also the slow statistical/benchmark scripts
python tests/run_all.py verify_xoshiro.py   # only the named scripts
```

The `.npy`/`.npz` reference data produced by exploratory runs is not tracked
(see `.gitignore`); the scripts that need it regenerate it on the fly or skip
the comparison when it is absent.
