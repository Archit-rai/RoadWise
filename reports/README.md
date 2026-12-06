# Reports and experiment tracking

Record every meaningful experiment, including unsuccessful runs. Do not overwrite baseline results.

At minimum, capture:
- Run ID and date.
- Dataset release, subset, split, and preprocessing version.
- Model architecture/variant and pretrained checkpoint source.
- Image size, batch size, epochs, optimiser/hyperparameters when known.
- Precision, recall, mAP50, mAP50-95, per-class metrics, and inference speed when measured.
- Hardware/runtime and software versions.
- Validation/test protocol and confidence/IoU settings.
- Important false positives, false negatives, and qualitative observations.

Never enter guessed values. Use blank fields or `not measured` when a metric is unavailable. Do not treat training metrics as final test performance.
