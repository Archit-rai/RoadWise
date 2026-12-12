# ROADWISE
## AI-Powered Indian Road Perception and Driver Awareness System

RoadWise is an experimental computer-vision prototype that runs two specialised object detectors on road images and video:

1. **Road-damage detection** — five categories: longitudinal crack, transverse crack, alligator crack, other road damage and pothole.
2. **Indian traffic-sign detection** — 56 active traffic-sign categories.

The detectors are trained and evaluated independently because they use different datasets and label spaces. A Gradio interface has been implemented to run either or both models on the same image/video and render colour-coded detections.

> **Status (12 December 2026):** both YOLO11n models trained and evaluated; dataset audits and evidence exports completed; dual-model Gradio interface code implemented. Kaggle located both checkpoints and launched the local Gradio server, but the public share URL still needs FRPC tunnel setup and end-to-end browser verification.

## Current test results

| Detector | Test images / instances | Precision | Recall | mAP@0.50 | mAP@0.50:0.95 |
|---|---:|---:|---:|---:|---:|
| Road damage — Stage 4 | 5,758 / 9,675 | 62.16% | 53.15% | 56.28% | 30.01% |
| Indian traffic signs — 56 classes | 666 / 750 | 94.26% | 80.36% | 86.31% | 76.67% |

**Important:** these are separate evaluations on different datasets and class spaces. Do not average them or call either mAP value "accuracy". The damage test split had already been consulted during an earlier Stage 2 comparison, so it is not a pristine first-time blind test.

## Datasets

### Road damage
- Dataset: [RDD2022 Kaggle mirror](https://www.kaggle.com/datasets/aliabdelmenam/rdd-2022).
- Prepared split: 26,869 train, 5,758 validation, 5,758 test images.
- The current prepared RDD copy is multi-country, not India-only.
- Final exported audit: 65,708 labelled boxes and 11,724 empty-label images.

### Indian traffic signs
- Dataset: [Custom Indian Traffic Sign Dataset (COCO)](https://www.kaggle.com/datasets/hemanthande24/custom-indian-traffic-sign-dataset-coco).
- Prepared split: 6,834 train, 333 validation and 666 test images.
- 56 active COCO categories remapped to YOLO IDs 0–55; one unused dummy category excluded.
- No background-only/no-sign images are present in the provided splits.

See [the technical report](reports/TECHNICAL_REPORT.md) for audit details, training configurations, per-class results, confusion matrices, smoke tests and limitations.

## Demo

The Gradio inference interface provides:
- image upload and webcam snapshots;
- video upload and webcam recording;
- separate enable switches and confidence thresholds for both detectors;
- blue road-damage boxes and green traffic-sign boxes;
- annotated output, class names, confidence values and class counts.

See [demo setup notes](demo/README.md). Model weights are not stored in this public repository. The Kaggle notebook uses the private model-backup dataset to restore the best checkpoints. The FRPC executable is required by Gradio to create its temporary public share link; `http://0.0.0.0:7860` is an internal server address and is not the browser share URL.

## Key findings and limitations

- Pothole recall is **38.17%** on the road-damage test split; pothole detection is the clearest model weakness.
- One external pothole still-image smoke test produced no detections. A school-ahead sign still produced one sign detection at confidence 0.912.
- The external rural-road video produced 392 damage detections across 167 inferred frames. The video has no ground-truth annotations, so these counts are qualitative only.
- Traffic-sign test support is only 3–24 objects per class; high per-class AP on small support must be interpreted cautiously.
- No negative/no-sign images in the sign dataset means false-positive behaviour on ordinary roads is not yet adequately measured.
- Exact-hash split checks found no cross-split duplicates, but near-duplicate or same-sequence leakage is not ruled out.
- RoadWise does not estimate physical distance, collision probability or safe speed, and does not provide a safety-certified driving recommendation.

## Reproducibility and assets

The project evidence export contains model checkpoints, training arguments and histories, evaluation JSON/CSVs, confusion matrices, dataset-audit summaries and qualitative media outputs. Checkpoints and source datasets are kept outside this public repository to avoid large-file and licensing issues. Verify dataset/model redistribution permissions before publishing weights or derived imagery.

## Repository layout

```text
RoadWise/
├── configs/          # Versioned configs
├── data/             # Dataset provenance notes; datasets stay local/private
├── demo/             # Inference application setup notes
├── models/           # Checkpoint policy; model weights stay local/private
├── notebooks/        # Training and evaluation notebooks
├── reports/          # Technical report and experiment records
├── src/roadwise/     # Reusable project modules
├── tests/            # Lightweight checks
└── outputs/          # Predictions and generated assets (not raw datasets)
```

## Development environment
- Python 3.13.16 in the captured Kaggle runtime.
- Ultralytics 8.4.233; PyTorch 2.11.0+cu130; CUDA 13.0.
- Two NVIDIA Tesla T4 GPUs were visible; the saved training arguments selected device 0.
- Local Windows PyTorch has previously encountered a Code Integrity/DLL issue. Do not disable Windows security controls; use the hosted Kaggle environment for the interview demo.

## Safety boundary
RoadWise is a prototype for learning and demonstration only. It is not a certified ADAS or autonomous-driving system. Do not rely on it for real driving decisions. A detector confidence score is not a calibrated probability of danger.

## Author
**Archit Rai** · [GitHub](https://github.com/Archit-rai)
