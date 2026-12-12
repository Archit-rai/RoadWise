# ROADWISE
## AI-Powered Indian Road Perception and Driver Awareness System

RoadWise is an experimental computer-vision prototype that analyses road images and video using two independent object detectors:

1. **Road-damage detection** — longitudinal cracks, transverse cracks, alligator cracks, other road damage and potholes (5 classes).
2. **Indian traffic-sign detection** — 56 active sign categories.

The models use separate datasets and label spaces. A Gradio interface now loads both checkpoints and can run both detectors on the same image/video, showing colour-coded bounding boxes, labels and confidence scores.

> **Project status (12 December 2026):** both YOLO11n models trained and evaluated; prepared datasets and training artifacts audited; dual-model Gradio app launched successfully in Kaggle; both checkpoints visibly loaded in the app. The public Gradio link is temporary. Full image/video inference smoke tests are being completed separately.

## Demonstrated test results

| Detector | Test images / instances | Precision | Recall | mAP@0.50 | mAP@0.50:0.95 |
|---|---:|---:|---:|---:|---:|
| Road damage — Stage 4 | 5,758 / 9,675 | 62.16% | 53.15% | 56.28% | 30.01% |
| Indian traffic signs — 56 classes | 666 / 750 | 94.26% | 80.36% | 86.31% | 76.67% |

These are two independent object-detection evaluations on different datasets. They are **not** a combined score and must not be described as classification accuracy. The RDD test split had already been consulted during an earlier Stage 2 comparison, so the Stage 4 test result is not a pristine first-use blind estimate.

## System workflow

1. Input: uploaded image, uploaded video, webcam snapshot or webcam recording.
2. Damage branch: YOLO11n predicts 5 road-damage classes.
3. Sign branch: YOLO11n predicts 56 traffic-sign classes.
4. Presentation layer: merges visual overlays (blue = damage, green = sign) and lists detections separately.
5. Video mode: samples frames at a configurable stride and exports an annotated MP4.

The two models remain independent. The UI combines their visual outputs; it does not merge their training metrics.

## Datasets

### Road damage — RDD2022
- Source: https://www.kaggle.com/datasets/aliabdelmenam/rdd-2022
- Prepared split: 26,869 train, 5,758 validation, 5,758 test images.
- Scope: multi-country road imagery, **not India-only**.
- 65,708 labelled boxes after cleaning and 11,724 empty-label images.

### Indian traffic signs
- Source: https://www.kaggle.com/datasets/hemanthande24/custom-indian-traffic-sign-dataset-coco
- Prepared split: 6,834 train, 333 validation, 666 test images.
- 56 active categories remapped to YOLO IDs 0–55.
- No background-only/no-sign images were present in the provided splits.

See [dataset provenance and preparation](data/README.md) for counts, class mapping and caveats.

## Technology choices

| Technology | Role |
|---|---|
| Python | Project implementation and experiment workflows |
| YOLO11n / Ultralytics | Lightweight object detection for both tasks |
| PyTorch | Model training and inference backend |
| OpenCV | Image/video reading, frame handling and annotation overlays |
| NumPy / Pandas | Array operations, metric and experiment analysis |
| Gradio | Browser-based image/video/webcam demo interface |
| Kaggle GPU runtime | Hosted training and demo inference using Tesla T4 |

## Run the demo

### Kaggle
1. Attach the private model-backup dataset and restore both best.pt files to the Kaggle working directory.
2. Attach the demo application or clone this repository.
3. Install demo packages from demo/requirements.txt in the Kaggle runtime.
4. Run python demo/launch_kaggle.py from the repository root, or run python launch_kaggle.py from inside demo/.
5. Open the generated https://*.gradio.live URL. Keep the notebook cell running.

A Linux x86-64 Gradio FRPC binary is required for the temporary share tunnel. The app server address http://0.0.0.0:7860 is internal to the Kaggle runtime; use the generated HTTPS share URL in a browser.

### Local Windows
Place the two checkpoints at models/damage_best.pt and models/sign_best.pt, create a Python environment, install demo/requirements.txt, then run demo/launch_local.bat. This machine has previously encountered a Windows Code Integrity / PyTorch DLL issue; do not disable Windows security controls. Use Kaggle if local PyTorch cannot load.

## Current findings and limitations

- Pothole recall is 38.17% on the road-damage test set, the main weakness to improve.
- The traffic-sign test set has low support per class (3–24 objects in the current summary).
- The supplied traffic-sign dataset contains no background-only/no-sign images, limiting false-positive evaluation on ordinary road scenes.
- Exact-hash audit found no cross-split duplicates, but near-duplicate or same-sequence leakage is not ruled out.
- External public images/video are qualitative smoke tests without ground-truth annotations; their detections are not accuracy measurements.
- RoadWise currently does not implement vehicle detection, lane detection, traffic-light state recognition, distance estimation, collision-risk assessment, or safe-speed recommendations. These remain future-work ideas.
- RoadWise is not a certified ADAS or autonomous-driving system and must not be relied on for real driving decisions.

## Repository structure

    RoadWise/
    ├── configs/          # Dataset and inference configuration
    ├── data/             # Dataset provenance; actual data stays local/private
    ├── demo/             # Dual-model Gradio app and launchers
    ├── models/           # Checkpoint metadata; weights stay local/private
    ├── notebooks/        # Research/training notebooks (large outputs excluded)
    ├── reports/          # Project and technical documentation
    ├── src/roadwise/     # Reusable project modules
    ├── tests/            # Lightweight tests
    └── outputs/          # Generated outputs excluded from Git

## Security and data policy

The repository intentionally excludes .env files, credentials, private keys, Kaggle tokens, datasets, model weights, private footage, and generated runtime outputs. See .gitignore and SECURITY.md. Verify dataset and pretrained-weight redistribution rights before publishing any derived artifacts.

## Author

**Archit Rai** · https://github.com/Archit-rai
