# Notebooks

Use notebooks for exploration, dataset inspection, training experiments, and evaluation.

Conventions:
- Give each notebook a clear purpose and numbered prefix, for example `01_dataset_audit.ipynb`.
- Keep data paths configurable; do not hard-code personal Windows paths.
- Record package versions, runtime/GPU details, dataset version, and random seeds where applicable.
- Keep large outputs, embedded videos, and copied datasets out of committed notebooks.
- Restart and run all cells before treating a notebook as reproducible.
- Put reusable logic into `src/roadwise/` rather than maintaining multiple notebook-only copies.
