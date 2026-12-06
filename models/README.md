# Local model artifacts

Model checkpoints and exported engines belong here locally but are excluded from Git.

For every model used, document:
- Model family, exact variant, and version.
- Official source and download date.
- Model-weight licence and any usage restrictions.
- Training dataset and split.
- Training configuration and experiment record.
- Checkpoint checksum when practical.

Do not commit large model weights (`.pt`, `.pth`, `.onnx`, `.engine`) to this repository.
