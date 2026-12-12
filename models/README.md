# RoadWise model registry

Model weights are stored in private Kaggle datasets / local storage and are intentionally **not committed** to this repository. Do not add .pt, .pth, ONNX, TensorRT, or other exported binary weights without an explicit size/licence review.

## Road-damage detector

- Architecture: Ultralytics YOLO11n object detector.
- Classes: 5.
- Parameters: 2,605,855.
- Best checkpoint: Stage 4 best.pt, approximately 5.25 MB.
- SHA-256: cd3c3508bddb6b8b9b37cabb95432e4074b02452038ee4d39007b229aa9dee2a.
- Dataset: prepared multi-country RDD2022 mirror.
- Training: Stage 4 fine-tuning from Stage 3 best checkpoint; 30 recorded epochs, 640 image size, batch 16, AdamW, initial learning rate 0.00015, weight decay 0.0005.
- Test metrics: precision 0.6216, recall 0.5315, mAP@0.50 0.5628, mAP@0.50:0.95 0.3001.
- Class order: longitudinal_crack, transverse_crack, alligator_crack, other_road_damage, pothole.

## Indian traffic-sign detector

- Architecture: Ultralytics YOLO11n object detector.
- Classes: 56 active categories.
- Parameters: 2,618,248.
- Best checkpoint: best.pt, approximately 5.28 MB; best epoch recorded as 63.
- SHA-256: 6c5116daa6b0e29325b68e4aa3d8bda0a1ae3d499c815b9b95a65be90ba61c3d.
- Dataset: Custom Indian Traffic Sign Dataset, COCO-to-YOLO conversion.
- Training: 78 epochs recorded (80 maximum with a 3-hour time cap), 640 image size, batch 8, AdamW, initial learning rate 0.001, weight decay 0.0005.
- Test metrics: precision 0.9426, recall 0.8036, mAP@0.50 0.8631, mAP@0.50:0.95 0.7667.
- Exact class order is recorded in configs/indian_traffic_signs.yaml.

## Runtime

Captured Kaggle runtime: Python 3.13.16, Ultralytics 8.4.233, PyTorch 2.11.0+cu130, CUDA 13.0; two Tesla T4 GPUs were visible and saved training arguments selected device 0.

## Evaluation cautions

- The two detectors use different datasets and class spaces. Their metrics must remain separate; do not average mAP values into a combined accuracy.
- The RDD test split had already been consulted in an earlier Stage 2 comparison. Treat the reported Stage 4 test metrics accordingly rather than describing them as a pristine first-time blind test.
- Pothole recall is 0.3817, the clearest road-damage weakness.
- The sign test split has low per-class support and contains no background-only/no-sign examples.
- See reports/TECHNICAL_REPORT.md for per-class results and limitations.

## Local checkpoint placement for the demo

The app looks for models/damage_best.pt and models/sign_best.pt.

Alternatively, set ROADWISE_DAMAGE_WEIGHTS and ROADWISE_SIGN_WEIGHTS environment variables to private checkpoint paths. Do not commit the checkpoints or any credentials.
