# ROADWISE
## AI-Powered Indian Road Perception and Driver Awareness System

RoadWise is a learning-oriented computer-vision project focused on understanding Indian road scenes. The planned prototype combines **road-damage detection** with **traffic-sign recognition**, then presents clear, confidence-aware driver-awareness messages.

> **Project status:** Initial scaffold. No model has been trained or evaluated in this repository yet. Accuracy, speed, and safety-performance claims will be added only after reproducible experiments.

## Project idea

A road image or video is processed by two perception modules:

1. **Road-damage perception:** identify potholes and selected road-crack categories.
2. **Traffic-sign perception:** identify a limited, verified set of Indian traffic signs.
3. **Context and awareness layer:** combine detections, apply simple confidence and repeated-frame rules, log events, and produce an annotated video and summary.

The first implementation will likely use two lightweight detectors because the modules may use different datasets and annotation formats. A single unified model is not assumed.

## Target MVP

- Audit dataset source, licence, annotation format, class distribution, and split quality.
- Inspect images and labels before training.
- Establish a pretrained baseline.
- Fine-tune a lightweight detector where dataset access and compute permit.
- Evaluate on held-out data using precision, recall, mAP (with thresholds stated), per-class metrics, and qualitative error analysis.
- Run inference on images and recorded road videos.
- Save annotated video, detection events, and a basic summary.
- Test on road footage not used for training and document limitations.

## What makes the prototype useful?

The intended contribution is the **end-to-end engineering**: verified data preparation, two perception modules, temporal confirmation of detections, explainable awareness messages, reproducible evaluation, and documented failure cases. The project does not claim a novel detection architecture.

## Explicit safety boundaries

RoadWise is an experimental driver-awareness prototype. It is **not** a certified ADAS, autonomous-driving, collision-prevention, or road-safety system. Unless separately implemented and validated, it does not estimate physical distance, predict collisions, assess actual danger, or recommend safe vehicle speeds. A model confidence score is not a probability that a road event is safe or dangerous.

## Repository layout

```text
RoadWise/
├── configs/                 # Versioned, non-secret experiment settings
├── data/
│   ├── raw/                 # Local only; original datasets are not committed
│   ├── processed/           # Local only; generated datasets are not committed
│   └── README.md            # Dataset provenance and audit notes
├── notebooks/               # Exploration, training, and evaluation notebooks
├── reports/                 # Experiment log and project documentation
├── src/
│   ├── roadwise/             # Reusable project code
│   ├── data/                 # Dataset inspection and conversion
│   └── inference/             # Image and video inference
├── tests/                    # Lightweight checks
├── models/                   # Local model weights; not committed
├── outputs/                  # Local predictions and generated files
├── videos/                   # Local demo footage; not committed
├── requirements.txt          # General project dependencies
└── requirements-ml.txt       # ML framework dependencies
```

Some folders are intentionally represented by small README or placeholder files. Large local assets should not be added to Git.

## Development environment

- Python target: **3.11.9**.
- Local development: Windows, for code, data inspection, preprocessing, and lightweight testing.
- Training: hosted NVIDIA GPU runtime such as Google Colab or Kaggle, subject to availability.
- The local PyTorch/Ultralytics installation has encountered a Windows Security Code Integrity/DLL loading issue. Do not disable or bypass Windows security controls for this project. Verify framework and CUDA availability inside the chosen hosted runtime before training.

Use the dedicated local virtual environment and Jupyter kernel already created for RoadWise. Keep environment-specific setup notes out of committed secrets or machine-specific paths.

## Dataset and model governance

Before using any dataset or pretrained model, record:
- Original source URL and access date.
- Dataset/model version and applicable licence.
- Permission for training, modification, attribution, and redistribution.
- Actual downloaded file counts, annotation format, classes, and splits.
- Any filtering, conversion, deduplication, or split-generation procedure.

Do not upload restricted dataset imagery, private road footage, model weights, credentials, API keys, tokens, cookies, or personal data. Keep large assets in local storage or an approved cloud drive and document how to obtain them.

## Evaluation rules

- Keep training, validation, and final test data separate.
- Avoid leakage between adjacent frames or related road sequences.
- Report per-class performance, not only one aggregate score.
- Preserve baseline results and record every experiment.
- Inspect false positives, false negatives, and difficult cases such as shadows, low light, blur, and occlusion.
- State the exact dataset split, metric definition, confidence/IoU settings, and model version beside every reported result.
- Never present a target accuracy as an achieved result without measurement.

## Current project checklist

- [x] GitHub repository created.
- [x] Initial project scope and safety boundaries documented.
- [x] Python development environment created locally.
- [ ] Dataset access, licence, annotation, and class audit.
- [ ] Reproducible data preparation and split.
- [ ] Pretrained road-damage baseline.
- [ ] Fine-tuned road-damage detector and held-out evaluation.
- [ ] Traffic-sign dataset feasibility and licence audit.
- [ ] Traffic-sign baseline/fine-tuning, if the data is suitable.
- [ ] Image and video inference.
- [ ] Context-aware event and alert logic.
- [ ] End-to-end tests, report, demo, and interview preparation.

## Working principles

1. Build a small working baseline before adding features.
2. Understand the code; do not treat copied code or a successful run as proof of understanding.
3. Make small, reviewable commits.
4. Record experiments and preserve reproducibility.
5. Prefer measured results and honest limitations over inflated claims.

## Author

**Archit Rai** · [GitHub](https://github.com/Archit-rai)

This repository is a work in progress. Implementation status and measured results will be updated as experiments are completed.
