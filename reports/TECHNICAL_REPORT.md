# RoadWise Technical Report
**Author:** Archit Rai · B.Tech Computer Science and Engineering, KIIT  
**Evidence date:** 12 December 2026  
**Project:** AI-Powered Indian Road Perception and Driver Awareness System

## 1. Executive summary
RoadWise currently contains two task-specific object detectors: a five-class road-damage detector and a 56-class Indian traffic-sign detector. Both are YOLO11n models trained/evaluated in a Kaggle GPU runtime. A Gradio UI has been implemented to run both detectors on the same image/video. The app has since launched successfully in Kaggle and the browser interface visibly confirmed both checkpoints as loaded; full image/video inference checks should be recorded separately.

| Detector | Test images / instances | Precision | Recall | mAP@0.50 | mAP@0.50:0.95 |
|---|---:|---:|---:|---:|---:|
| Road damage (Stage 4) | 5,758 / 9,675 | 62.16% | 53.15% | 56.28% | 30.01% |
| Indian traffic signs (56 classes) | 666 / 750 | 94.26% | 80.36% | 86.31% | 76.67% |

These are separate evaluations on different datasets and label spaces. They must not be averaged or described as one combined accuracy. mAP is an object-detection metric, not ordinary classification accuracy.

## 2. Problem statement and scope
The prototype explores camera-based detection of road-surface damage and Indian traffic signs. It localises selected objects and labels them with class and confidence. It does not currently implement lane detection, vehicle/pedestrian detection, object tracking, temporal confirmation, distance estimation, collision-risk assessment, safe-speed recommendation, embedded deployment or hardware integration. It is not a certified ADAS.

## 3. System design
Each input image/frame is passed independently to:
- **Damage detector:** YOLO11n, five classes. Boxes are drawn blue.
- **Traffic-sign detector:** YOLO11n, 56 classes. Boxes are drawn green.

The Gradio interface supports image upload, webcam snapshots, video upload and webcam-recorded video. It includes per-model enable switches, confidence thresholds, annotated outputs, class names, detection confidence and class counts. Video inference supports frame stride and a maximum processing duration. The two model outputs are shown together, but no combined metric is calculated.

## 4. Dataset preparation and audit

### 4.1 RDD2022 road-damage data
Source: [RDD2022 Kaggle mirror](https://www.kaggle.com/datasets/aliabdelmenam/rdd-2022). The prepared copy is multi-country, not India-only.

| Split | Images | Label files | Boxes | Empty labels |
|---|---:|---:|---:|---:|
| Train | 26,869 | 26,869 | 46,293 | 8,097 |
| Validation | 5,758 | 5,758 | 9,740 | 1,837 |
| Test | 5,758 | 5,758 | 9,675 | 1,790 |
| Total | 38,385 | 38,385 | 65,708 | 11,724 |

Classes: `longitudinal_crack`, `transverse_crack`, `alligator_crack`, `other_road_damage`, `pothole`.

### 4.2 Custom Indian traffic-sign data
Source: [Custom Indian Traffic Sign Dataset (COCO)](https://www.kaggle.com/datasets/hemanthande24/custom-indian-traffic-sign-dataset-coco).

| Split | Images | Objects | Empty-label images |
|---|---:|---:|---:|
| Train | 6,834 | 7,525 | 0 |
| Validation | 333 | 364 | 0 |
| Test | 666 | 750 | 0 |
| Total | 7,833 | 8,639 | 0 |

The COCO metadata contained 57 categories; category ID 0 (name `a`) had no training annotations and was excluded. The 56 active categories were remapped to contiguous YOLO IDs 0–55. Two duplicate annotation rows were removed from the training source. Boundary-crossing boxes were clipped during COCO-to-YOLO conversion. The exported evidence audit recorded 261 train and 2 test boxes crossing image boundaries, while a later rebuild log reported 22 train and 0 test; the exact count needs reconciliation against the precise source revision and is therefore not asserted as a single value here. The supplied splits contain no background-only/no-sign images.

### 4.3 Audit findings
- No exact filename overlap across train/validation/test was found for either dataset.
- Exact file-hash audit found zero cross-split duplicate groups (38,384 road-damage hashes and 7,832 traffic-sign hashes checked).
- No image decode errors, missing/orphan labels, malformed rows, invalid class IDs or invalid numeric rows were reported by the exported audit.
- RDD empty-label images: 11,724 across the three splits.
- Boundary-crossing RDD boxes reported by the audit: 2,333 train / 482 validation / 474 test. Traffic-sign clipping counts differ between the exported audit and a later rebuild log (261 train / 2 test versus 22 train / 0 test); reconcile the source revision before treating the precise count as final.
- Exact-hash checking does not rule out near-duplicate images or neighbouring frames from the same video sequence.

## 5. Model training
### 5.1 Road damage Stage 4
Stage 4 fine-tuned the Stage 3 best checkpoint for 30 recorded epochs. Configuration: YOLO11n, image size 640, batch 16, AdamW, LR 0.00015, weight decay 0.0005, patience 8, seed 42, deterministic mode, cosine LR, close-mosaic 10. Augmentations included mosaic 1.0, horizontal flip 0.5, HSV changes, translation 0.1 and scale 0.5.

### 5.2 Traffic signs
Started from pretrained `yolo11n.pt`; 80 epochs maximum with a three-hour time cap; the log records 78 epochs. The selected best checkpoint was epoch 63. Configuration: image size 640, batch 8, AdamW, LR 0.001, weight decay 0.0005, patience 15, seed 42, cosine LR and close-mosaic 10. Augmentations included HSV, rotation 5 degrees, translation 0.08, scale 0.3 and mosaic 0.5; horizontal/vertical flips were disabled.

| Setting | Damage Stage 4 | Traffic signs |
|---|---|---|
| Model | YOLO11n fine-tuned from Stage 3 | Pretrained YOLO11n |
| Epochs recorded | 30 | 78 (80 max; 3-hour cap) |
| Image size / batch | 640 / 16 | 640 / 8 |
| Optimizer / initial LR | AdamW / 0.00015 | AdamW / 0.001 |
| Weight decay | 0.0005 | 0.0005 |
| Best checkpoint | Stage 4 best.pt | best.pt selected at epoch 63 |
| Logged run time | ~10,471 s (~2.91 h) | ~5,626 s (~1.56 h) |

### 5.3 Runtime and model size
Runtime: Python 3.13.16, Ultralytics 8.4.233, PyTorch 2.11.0+cu130, CUDA 13.0, OpenCV 4.14.0. Two Tesla T4 GPUs were visible; saved arguments selected device 0.

| Model | Classes | Parameters | Best checkpoint size |
|---|---:|---:|---:|
| Road damage | 5 | 2,605,855 | 5.25 MB |
| Traffic signs | 56 | 2,618,248 | 5.281 MB |

## 6. Evaluation metrics and test results
Precision and recall describe matched detections at the evaluator's operating point. AP is the area under a class precision-recall curve. mAP@0.50 averages AP at IoU 0.50. mAP@0.50:0.95 averages AP over IoU thresholds 0.50 to 0.95 in 0.05 steps.

| Metric | Road damage | Traffic signs |
|---|---:|---:|
| Precision | 0.6216 | 0.9426 |
| Recall | 0.5315 | 0.8036 |
| mAP@0.50 | 0.5628 | 0.8631 |
| mAP@0.50:0.95 | 0.3001 | 0.7667 |
| Test images | 5,758 | 666 |
| Ground-truth instances | 9,675 | 750 |

Reported evaluator timing components per image (preprocess + inference + postprocess) total approximately 5.21 ms for damage and 6.36 ms for signs on the Kaggle runtime. This is not end-to-end Gradio latency and is not a guarantee for other hardware.

### 6.1 Road-damage per-class test results
| Class | n | Precision | Recall | AP50 | AP50:95 |
|---|---:|---:|---:|---:|---:|
| Longitudinal crack | 3,925 | 61.39% | 48.69% | 52.55% | 28.81% |
| Transverse crack | 1,675 | 57.42% | 50.45% | 51.42% | 24.81% |
| Alligator crack | 1,537 | 68.15% | 57.58% | 63.69% | 33.51% |
| Other road damage | 1,587 | 64.56% | 70.89% | 71.54% | 44.36% |
| Pothole | 951 | 59.31% | 38.17% | 42.18% | 18.56% |

Pothole recall is the principal weakness. The detector misses a meaningful share of labelled potholes. Other road damage is the strongest class by AP50 and recall.

### 6.2 Traffic-sign class analysis
The test set has only 3–24 instances per class. Lower AP50 examples include left reverse bend (61.77%, n=14), gap in median (67.15%, n=13), height limit (68.61%, n=17), steep descent (69.48%, n=6) and right reverse bend (70.86%, n=13). Some classes reach AP50 1.00, but several have small supports; these values should not be interpreted as proof of broad real-world generalisation.

## 7. Training behaviour and overfitting audit
- Road damage validation at the final Stage 4 epoch: mAP50 56.66%, mAP50:0.95 30.46%; test: 56.28% and 30.01%. Train/validation losses decreased across the recorded continuation.
- Traffic-sign peak validation mAP50: 87.58%; peak validation mAP50:0.95: 77.82%; test: 86.31% and 76.67%. Validation metrics plateaued after the peak and the best checkpoint was selected at epoch 63.
- The small aggregate gaps are encouraging but do not prove absence of overfitting. Traffic-sign validation is only 333 images / 364 objects.
- **Test-set reuse disclosure:** the RDD test split was consulted during an earlier Stage 2 comparison. The Stage 4 test score is therefore not a pristine first-time blind estimate. Future model selection should use validation only and reserve a new independent test set.

## 8. External qualitative smoke tests
These media are unlabelled; no ground-truth boxes exist, so their outputs are not accuracy measurements.

| Input | Damage detections | Sign detections | Observation |
|---|---:|---:|---|
| Wikimedia pothole still | 0 | 0 | No detection on this example; retained as a failure case. |
| Wikimedia school-ahead sign still | 0 | 1 | `school ahead` detected at confidence 0.912. |
| External rural-road video | 392 over 167 inferred frames | 0 | 20 seconds sampled at stride 3; 26.69 inferred frames/s. |

A separate Cuttack road-video download attempt returned HTTP 429 and was not evaluated. Still image sources: KEmel49, [Potholes on road](https://commons.wikimedia.org/wiki/File:Potholes_on_road.jpg) and [School ahead road sign](https://commons.wikimedia.org/wiki/File:School_ahead_road_sign.jpg), Wikimedia Commons, CC BY-SA 4.0. Verify attribution/share-alike requirements before redistributing edited images.

## 9. Known limitations and next steps
1. Improve pothole recall using targeted examples (water-filled, shadowed, small/far defects); review missed cases and tune thresholds on validation only.
2. Add background-only/no-sign road images and measure false positives on ordinary roads.
3. Expand rare traffic-sign classes and class-wise test support.
4. Use source/video-sequence-aware splitting and perceptual near-duplicate checks.
5. Acquire a new, untouched external road test set.
6. The temporary Gradio HTTPS link has been generated and both checkpoints were confirmed loaded in the browser; finish recording image, video and webcam inference smoke-test outputs.
7. Add temporal confirmation and event logging only after base perception improves.
8. Verify dataset and pretrained-weight licences before public redistribution; keep raw datasets and model weights out of the repo until permission is confirmed.

## 10. Safety statement
RoadWise is for learning and demonstration only. It is not certified for road use and must not be relied on for driving decisions. Confidence values are not calibrated danger probabilities; no distance, collision risk or safe speed is estimated.

## References
- [Ultralytics YOLO11](https://docs.ultralytics.com/models/yolo11/)
- [Ultralytics detection metrics](https://docs.ultralytics.com/guides/yolo-performance-metrics/)
- [RDD2022 Kaggle mirror](https://www.kaggle.com/datasets/aliabdelmenam/rdd-2022)
- [Custom Indian Traffic Sign Dataset](https://www.kaggle.com/datasets/hemanthande24/custom-indian-traffic-sign-dataset-coco)
