<!-- RoadWise GitHub README -->

<div align="center">
  <img src="assets/roadwise-hero.svg" alt="RoadWise — AI-powered road perception and driver awareness" width="100%" />

  <h1>ROADWISE</h1>
  <h3>AI-Powered Indian Road Perception &amp; Driver Awareness System</h3>

  <p>
    <em>See the road. Read the signs. Build a smarter layer of driver awareness.</em>
  </p>

  <p>
    <a href="https://github.com/Archit-rai/RoadWise"><img src="https://img.shields.io/badge/Project-RoadWise-101c32?style=for-the-badge&logo=github&logoColor=white" alt="Project RoadWise" /></a>
    <img src="https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.13" />
    <img src="https://img.shields.io/badge/YOLO-11n-8A2BE2?style=for-the-badge" alt="YOLO11n" />
    <img src="https://img.shields.io/badge/Ultralytics-8.4.233-111827?style=for-the-badge" alt="Ultralytics 8.4.233" />
    <img src="https://img.shields.io/badge/PyTorch-2.11-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch 2.11" />
    <img src="https://img.shields.io/badge/Gradio-Demo-F97316?style=for-the-badge&logo=gradio&logoColor=white" alt="Gradio" />
  </p>

  <p>
    <strong>Two specialised detectors · 61 object categories · One visual demo interface</strong>
  </p>
</div>

---

## ⚡ Project at a glance

**RoadWise** is an experimental computer-vision prototype that analyses road images and video with two independent, lightweight YOLO11n object detectors:

- **Road Damage Perception** — localises five road-surface damage categories, including cracks and potholes.
- **Indian Traffic-Sign Perception** — detects 56 active traffic-sign categories.

The two models have different training datasets and label spaces. The Gradio application can run either detector or both on the same input, then present their predictions as colour-coded bounding boxes, labels and confidence scores.

> **Current build — 12 December 2026:** both models are trained and evaluated; the Gradio application has launched successfully in Kaggle, and both checkpoints were confirmed loaded in the browser interface. The public Gradio share link is temporary and tied to the active Kaggle session.

## 🧭 What RoadWise does

| Capability | Current implementation |
|---|---|
| Road-surface damage | 5 classes: longitudinal crack, transverse crack, alligator crack, other road damage, pothole |
| Traffic signs | 56 active Indian sign classes |
| Image input | Upload an image or capture a webcam snapshot |
| Video input | Upload a video or record from webcam |
| Dual inference | Run the damage and sign models independently on the same image/frame |
| Visual output | Blue boxes for damage; green boxes for traffic signs |
| Detection summary | Class name, confidence score, bounding-box coordinates and counts |
| Video controls | Configurable frame stride and processing-duration limit |
| Demo UI | Browser-based Gradio interface |

## 🕸️ System architecture

The application uses a **two-branch perception pipeline**. Each detector keeps its own learned weights, class mapping and evaluation metrics; the interface combines only their visual predictions.

```mermaid
flowchart TD
    A["Road Image / Video / Webcam"] --> B["Frame & Image Preparation"]
    B --> C["Road Damage YOLO11n"]
    B --> D["Indian Traffic-Sign YOLO11n"]
    C --> E["Damage Boxes + Labels + Confidence"]
    D --> F["Sign Boxes + Labels + Confidence"]
    E --> G["Combined Visualisation Layer"]
    F --> G
    G --> H["Annotated Image / Video + Detection Summary"]

    classDef input fill:#102b45,stroke:#15c8ee,color:#eef8ff
    classDef model fill:#20294b,stroke:#8b7cff,color:#ffffff
    classDef output fill:#3b1830,stroke:#ff5278,color:#ffffff
    class A,B input
    class C,D model
    class E,F,G,H output
```

### Why two specialised models?

Road damage and traffic signs are different visual tasks with different annotation sources and class definitions. Keeping separate detectors makes each task independently trainable, testable and replaceable. The UI runs both branches on a common input but does **not** create a combined accuracy or mAP score.

## 🧠 Model performance

The following values are from the exported test-evaluation evidence. Metrics are reported separately because the models use different datasets and label spaces.

| Test metric | Road Damage — Stage 4 | Indian Traffic Signs — 56 classes |
|---|---:|---:|
| Test images | 5,758 | 666 |
| Ground-truth instances | 9,675 | 750 |
| Precision | 62.16% | 94.26% |
| Recall | 53.15% | 80.36% |
| **mAP@0.50** | **56.28%** | **86.31%** |
| mAP@0.50:0.95 | 30.01% | 76.67% |

<details>
<summary><strong>How to read these metrics</strong></summary>

- **Precision:** among predicted detections, the proportion that match a ground-truth object under the evaluator's matching rules.
- **Recall:** the proportion of ground-truth objects that the detector successfully finds.
- **AP:** area under a class precision–recall curve.
- **mAP@0.50:** mean AP at an IoU threshold of 0.50.
- **mAP@0.50:0.95:** mean AP over IoU thresholds from 0.50 through 0.95 in 0.05 increments.

These are object-detection metrics, not ordinary classification accuracy. Do not average the two model scores into a single RoadWise accuracy.

</details>

**Evaluation note:** the RDD test split had already been consulted during an earlier Stage 2 comparison. The Stage 4 test result is therefore not a pristine first-use blind estimate.

## 🛣️ Road-damage model

**Dataset:** [RDD2022 Kaggle mirror](https://www.kaggle.com/datasets/aliabdelmenam/rdd-2022)

The prepared copy is multi-country road imagery; it is **not India-only**.

| Split | Images | Boxes after cleaning |
|---|---:|---:|
| Train | 26,869 | 46,293 |
| Validation | 5,758 | 9,740 |
| Test | 5,758 | 9,675 |
| **Total** | **38,385** | **65,708** |

**Class mapping**

| YOLO ID | Class |
|---:|---|
| 0 | Longitudinal crack |
| 1 | Transverse crack |
| 2 | Alligator crack |
| 3 | Other road damage |
| 4 | Pothole |

**Training configuration — Stage 4**

| Parameter | Value |
|---|---:|
| Model | YOLO11n fine-tuned from Stage 3 best checkpoint |
| Recorded continuation | 30 epochs |
| Image size | 640 |
| Batch size | 16 |
| Optimizer | AdamW |
| Initial learning rate | 0.00015 |
| Weight decay | 0.0005 |

## 🚦 Indian traffic-sign model

**Dataset:** [Custom Indian Traffic Sign Dataset (COCO)](https://www.kaggle.com/datasets/hemanthande24/custom-indian-traffic-sign-dataset-coco)

The source contained 57 COCO categories. One unused category was excluded; the 56 active classes were remapped to contiguous YOLO IDs 0–55.

| Split | Images | Objects after preparation |
|---|---:|---:|
| Train | 6,834 | 7,525 |
| Validation | 333 | 364 |
| Test | 666 | 750 |
| **Total** | **7,833** | **8,639** |

**Training configuration**

| Parameter | Value |
|---|---:|
| Model | Pretrained YOLO11n |
| Recorded epochs | 78 (80 maximum; 3-hour time cap) |
| Best checkpoint | Epoch 63 |
| Image size | 640 |
| Batch size | 8 |
| Optimizer | AdamW |
| Initial learning rate | 0.001 |
| Weight decay | 0.0005 |

The supplied sign splits contain no background-only/no-sign images, so false-positive behaviour on ordinary roads needs further evaluation.

## 🧰 Technology stack

| Technology | Why it is used |
|---|---|
| **Python** | Main implementation and experiment workflow |
| **YOLO11n / Ultralytics** | Lightweight object detection for two visual tasks |
| **PyTorch** | Deep-learning training and inference backend |
| **OpenCV** | Image/video decoding, frame handling and bounding-box overlays |
| **NumPy** | Image arrays and numerical operations |
| **Pandas** | Experiment tables and evaluation-result analysis |
| **Gradio** | Rapid browser-based image, video and webcam demo |
| **Kaggle GPU runtime** | Hosted model training and inference with NVIDIA Tesla T4 GPU access |

**Captured training runtime:** Python 3.13.16 · Ultralytics 8.4.233 · PyTorch 2.11.0+cu130 · CUDA 13.0. Two Tesla T4 GPUs were visible; the saved training arguments selected device 0.

## 🚀 Run the demo

The model weights are deliberately kept outside this public repository. You must supply the two private checkpoints before launching locally.

### Option A — Kaggle (recommended for this project)

1. Attach the private model-backup dataset and restore both `best.pt` checkpoints.
2. Attach or clone the RoadWise repository.
3. Install the demo dependencies in the Kaggle notebook:

   ```bash
   pip install -r demo/requirements.txt
   ```

4. Run the launcher from the repository root:

   ```bash
   python demo/launch_kaggle.py
   ```

5. Open the generated `https://*.gradio.live` URL. Keep the notebook cell running while using the app.

**Gradio tunnel note:** the Linux x86-64 FRPC executable must be available at `~/.cache/huggingface/gradio/frpc/frpc_linux_amd64_v0.3`. If it is missing, Gradio will explain how to obtain it. The address `http://0.0.0.0:7860` is an internal server bind address; use the generated HTTPS share URL in your browser.

### Option B — Local Windows

1. Create the virtual environment from the repository root:

   ```powershell
   py -3.11 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r demo/requirements.txt
   ```

2. Place the private checkpoints here:

   ```text
   models/
   ├── damage_best.pt
   └── sign_best.pt
   ```

3. Launch:

   ```powershell
   demo\launch_local.bat
   ```

This project previously encountered a Windows Code Integrity / PyTorch DLL loading issue. Do not disable Windows security controls to work around it; use the hosted Kaggle runtime if local PyTorch cannot load.

### Optional checkpoint environment variables

Instead of the default model paths, set these variables in your private runtime environment:

- `ROADWISE_DAMAGE_WEIGHTS`
- `ROADWISE_SIGN_WEIGHTS`

Never place checkpoint paths containing private information, API keys or tokens in committed source files.

## 🧪 External qualitative checks

A small set of public, unlabelled media was used for qualitative smoke testing. These observations are **not accuracy measurements**, because no ground-truth annotations were available.

| Media example | Observed output |
|---|---|
| Pothole still image | No detections from either model in this example |
| School-ahead sign still image | One `school ahead` detection at confidence 0.912 |
| Rural-road video | 392 damage detections across 167 sampled frames; no sign detections in that clip |

The examples are useful for inspecting behaviour, not for claiming general real-world performance.

## 🗺️ Roadmap — where RoadWise can go next

The current prototype establishes two perception branches. The following modules are **planned extensions**, not implemented features:

| Planned module | Intended contribution |
|---|---|
| **Vehicle detection** | Detect cars, buses, trucks, bikes and other road users |
| **Pedestrian & cyclist detection** | Add vulnerable-road-user awareness |
| **Lane detection / segmentation** | Identify lane markings, road boundaries and drivable regions |
| **Traffic-light recognition** | Detect traffic lights and classify red, amber and green states |
| **Multi-object tracking** | Maintain object identities across consecutive video frames |
| **Temporal event confirmation** | Reduce one-frame alerts by checking persistence across frames |
| **Road-event logging** | Store reviewed defect observations with timestamps and approximate location, subject to privacy controls |
| **Edge optimisation** | Evaluate quantisation and deployment on Jetson-class or other edge hardware |
| **Calibrated warning layer** | Add carefully validated, explainable driver-awareness messages |

A sensible next milestone is to improve pothole recall, add background/no-sign road examples, validate on a fresh Indian road-video set, and then expand the perception stack.

## ⚠️ Limitations & responsible-use boundary

- Pothole recall is 38.17% on the current road-damage test evaluation; this class needs improvement.
- Traffic-sign per-class test support is small, and the provided sign splits do not contain background-only images.
- Exact-hash checks found no cross-split duplicate groups, but near-duplicate or same-sequence leakage is not ruled out.
- External public media has no ground truth and cannot establish accuracy.
- The RDD test split was consulted during an earlier Stage 2 comparison.
- RoadWise does not currently estimate physical distance, collision probability, safe speed or actual danger severity.
- It is an educational prototype, **not a certified ADAS or autonomous-driving system**. Do not rely on it for real driving decisions.

## 📁 Repository structure

```text
RoadWise/
├── configs/
│   ├── default.yaml
│   ├── road_damage.yaml
│   └── indian_traffic_signs.yaml
├── data/
│   ├── raw/                  # Local-only source data (not committed)
│   ├── processed/            # Local-only converted data (not committed)
│   └── README.md             # Provenance, splits and class mapping
├── demo/
│   ├── app.py                # Dual-model Gradio interface
│   ├── launch_kaggle.py      # Kaggle checkpoint launcher
│   ├── launch_local.bat      # Windows launcher
│   └── requirements.txt
├── models/
│   └── README.md             # Model registry; weights are private
├── notebooks/
├── reports/
│   ├── PROJECT_DOCUMENTATION.md
│   ├── TECHNICAL_REPORT.md
│   └── experiment_log.csv
├── src/roadwise/
├── tests/
├── .gitignore
├── SECURITY.md
└── README.md
```

## 📚 Documentation

- [Concise Project Documentation](reports/PROJECT_DOCUMENTATION.md)
- [Detailed Technical Report](reports/TECHNICAL_REPORT.md)
- [Dataset Provenance & Class Mapping](data/README.md)
- [Model Registry & Checkpoint Details](models/README.md)
- [Demo Setup Instructions](demo/README.md)
- [Security & Privacy Policy](SECURITY.md)

## 🔐 Data & security policy

This repository intentionally excludes:
- `.env` files, Kaggle credentials, API keys and access tokens;
- raw or processed dataset archives and private road footage;
- model checkpoints and exported inference binaries;
- temporary Gradio tunnel binaries, runtime caches and generated outputs.

See [`.gitignore`](.gitignore) and [`SECURITY.md`](SECURITY.md). Dataset and model redistribution rights must be reviewed before publishing derived assets or weights.

---

<div align="center">
  <h3>Built as a learning-driven computer-vision prototype</h3>
  <p><strong>Archit Rai</strong> · B.Tech Computer Science &amp; Engineering · KIIT University</p>
  <p>
    <a href="https://github.com/Archit-rai">GitHub Profile</a> ·
    <a href="https://github.com/Archit-rai/RoadWise">Repository</a>
  </p>
  <sub>RoadWise — See the road. Read the signs.</sub>
</div>
