# RoadWise — Project Documentation

**AI-Powered Indian Road Perception & Driver Awareness System**  
**Author:** Archit Rai · B.Tech CSE, KIIT University  
**Document date:** 12 December 2026

## 1. Project overview
RoadWise is an experimental computer-vision prototype that detects selected road-surface defects and Indian traffic signs in camera images and video. It uses two independent lightweight YOLO11n object detectors: a five-class road-damage model and a 56-class Indian traffic-sign model. Predictions are presented as labelled bounding boxes with confidence values and class counts.

## 2. Problem and objectives
Manually reviewing road footage for surface defects and traffic signs is time-consuming. RoadWise explores automated visual detection to help highlight selected objects for review.

The project objectives are to:
- detect longitudinal cracks, transverse cracks, alligator cracks, other road damage and potholes;
- recognise 56 active Indian traffic-sign categories;
- prepare and audit datasets and evaluate both detectors separately; and
- provide an image/video inference interface for visual inspection.

## 3. System design
An image, video or webcam capture is prepared frame-by-frame and sent to two independent branches:
1. **Road-damage YOLO11n (5 classes):** blue bounding boxes.
2. **Traffic-sign YOLO11n (56 classes):** green bounding boxes.

The interface combines their visual outputs and reports each model's detections separately. It does not calculate a combined accuracy or mAP.

## 4. Datasets
### Road damage — RDD2022
The prepared RDD2022 copy is multi-country, not India-only.

| Split | Images | Boxes after cleaning |
|---|---:|---:|
| Train | 26,869 | 46,293 |
| Validation | 5,758 | 9,740 |
| Test | 5,758 | 9,675 |
| **Total** | **38,385** | **65,708** |

Three repeated annotation rows and one non-positive box were removed. Empty-label images were retained (11,724 total).

### Indian traffic signs
The COCO source contained one unused category; 56 active classes were remapped to YOLO IDs 0–55. Duplicate annotation rows were removed and boundary-crossing boxes were clipped during conversion.

| Split | Images | Objects after preparation |
|---|---:|---:|
| Train | 6,834 | 7,525 |
| Validation | 333 | 364 |
| Test | 666 | 750 |
| **Total** | **7,833** | **8,639** |

The supplied sign splits contain no background-only/no-sign images, which limits assessment of false positives on ordinary roads.

## 5. Model training
| Setting | Road damage | Traffic signs |
|---|---|---|
| Model | YOLO11n fine-tuned from Stage 3 | Pretrained YOLO11n |
| Recorded epochs | 30 (Stage 4 continuation) | 78 (80 max; 3-hour cap) |
| Image size / batch | 640 / 16 | 640 / 8 |
| Optimizer | AdamW | AdamW |
| Initial learning rate | 0.00015 | 0.001 |
| Weight decay | 0.0005 | 0.0005 |
| Best checkpoint | Stage 4 `best.pt` | `best.pt`, selected at epoch 63 |

Training runtime: Python 3.13.16, Ultralytics 8.4.233, PyTorch 2.11.0+cu130, CUDA 13.0. Two Tesla T4 GPUs were visible; saved training arguments selected device 0.

## 6. Held-out test results
| Metric | Road damage | Traffic signs |
|---|---:|---:|
| Test images / instances | 5,758 / 9,675 | 666 / 750 |
| Precision | 62.16% | 94.26% |
| Recall | 53.15% | 80.36% |
| mAP@0.50 | 56.28% | 86.31% |
| mAP@0.50:0.95 | 30.01% | 76.67% |

These are separate evaluations on different datasets and label spaces; they must not be averaged or described as one accuracy score. Road-damage pothole recall is 38.17% (AP@0.50 42.18%), the clearest model weakness. Traffic-sign validation contains only 333 images and 364 objects; per-class results have small support.

## 7. External qualitative smoke tests
The public still images and video used for these checks have no ground-truth annotations; observations are not accuracy measurements.

| Input | Observed output |
|---|---|
| Pothole still image | No detections from either model. |
| School-ahead sign still | One `school ahead` sign detection, confidence 0.912. |
| Rural-road video | 167 sampled frames from 20 seconds; 392 damage detections and 0 sign detections; frame stride 3; approximately 26.7 inferred frames/s in this run. |

## 8. Limitations and future work
- Improve pothole recall with targeted training examples and validation-only model/threshold selection.
- Add no-sign road images and evaluate false positives; expand rare sign classes.
- Sequence-aware split audits and perceptual near-duplicate checks are still needed.
- The RDD test split had been consulted in an earlier Stage 2 comparison; the current result is not a pristine first-time blind estimate.
- The public Gradio HTTPS URL was launched in Kaggle and both model checkpoints were confirmed loaded; complete image/video/webcam smoke-test outputs should be saved with the project evidence.
- Explore temporal confirmation and event logging after perception reliability improves.

## 9. Safety boundary
RoadWise is an academic prototype for learning and demonstration. It is not a certified ADAS or autonomous-driving system. It does not estimate physical distance, collision probability or safe speed and must not be relied on for real driving decisions.

## References
- [RDD2022 Kaggle dataset mirror](https://www.kaggle.com/datasets/aliabdelmenam/rdd-2022)
- [Custom Indian Traffic Sign Dataset](https://www.kaggle.com/datasets/hemanthande24/custom-indian-traffic-sign-dataset-coco)
- [Ultralytics YOLO11 documentation](https://docs.ultralytics.com/models/yolo11/)
- [Ultralytics detection metrics](https://docs.ultralytics.com/guides/yolo-performance-metrics/)
