# Dataset provenance and preparation

The source datasets and generated image/label folders are kept outside Git. This document records the versions used for the current RoadWise experiments.

## 1. Road-damage detection

- Dataset: RDD2022 (Kaggle mirror): https://www.kaggle.com/datasets/aliabdelmenam/rdd-2022
- Scope: multi-country road-damage imagery; the prepared copy is **not India-only**.
- YOLO classes, preserving the project mapping:
  0. longitudinal_crack
  1. transverse_crack
  2. alligator_crack
  3. other_road_damage
  4. pothole

| Split | Images | Boxes after cleaning | Empty-label images |
|---|---:|---:|---:|
| Train | 26,869 | 46,293 | 8,097 |
| Validation | 5,758 | 9,740 | 1,837 |
| Test | 5,758 | 9,675 | 1,790 |
| **Total** | **38,385** | **65,708** | **11,724** |

Preparation notes:
- Repeated annotation rows were removed from the prepared copy (2 train, 1 validation).
- One non-positive-width/height training box was removed.
- Missing or orphan label files and malformed annotation rows: none reported in the final preparation summary.
- The audit detected boxes extending beyond image boundaries in source labels (2,333 train, 482 validation, 474 test); retain the cleaned preparation procedure when reproducing training.
- Exact filename stem overlap across splits was zero. The audit checked 38,384 image hashes and found no exact cross-split duplicate groups. This does not rule out near-duplicates or adjacent frames from the same source sequence.

## 2. Indian traffic-sign detection

- Dataset: Custom Indian Traffic Sign Dataset (COCO): https://www.kaggle.com/datasets/hemanthande24/custom-indian-traffic-sign-dataset-coco
- Annotation source: COCO JSON, converted to YOLO detection format.
- 57 COCO categories were present; category ID 0 (name: a) had no training annotations and was excluded.
- The 56 active categories were remapped to contiguous YOLO IDs 0–55.
- Source category spellings are retained, including “compulsary”; do not silently rename labels without updating the class mapping and checkpoint metadata.

| Split | Images | Objects after preparation |
|---|---:|---:|
| Train | 6,834 | 7,525 |
| Validation | 333 | 364 |
| Test | 666 | 750 |
| **Total** | **7,833** | **8,639** |

Preparation notes:
- Two duplicate training annotation rows were removed.
- Boundary-crossing boxes were clipped during COCO-to-YOLO conversion. The exported evidence audit counted 261 train and 2 test boxes crossing image boundaries, while a later restore/rebuild log counted 22 train and 0 test; this discrepancy must be reconciled against the exact source data revision before the precise clipping count is treated as final.
- The supplied splits contain no background-only/no-sign images; false-positive behaviour on ordinary roads therefore needs additional testing.

### 56 active sign labels (YOLO ID order)

0. all motor vehicle prohibited
1. axle load limit
2. compulsary ahead
3. compulsary keep left
4. compulsary keep right
5. compulsary turn left ahead
6. compulsary turn right ahead
7. cross road
8. dangerous dip
9. falling rocks
10. gap in median
11. give way
12. guarded level crossing
13. height limit
14. horn prohibited
15. hospital ahead
16. hump or rough road
17. left hand curve
18. left reverse bend
19. left turn prohibited
20. loose gravel
21. men at work
22. narrow bridge ahead
23. narrow road ahead
24. no entry
25. no parking
26. no stopping or standing
27. overtaking prohibited
28. pass either side
29. pedestrian crossing
30. petrol pump ahead
31. quay side or river bank
32. restriction ends
33. right hand curve
34. right reverse bend
35. right turn prohibited
36. road widens ahead
37. roundabout
38. school ahead
39. side road left
40. side road right
41. slippery road
42. speed limit 100
43. speed limit 30
44. speed limit 50
45. staggered intersection
46. steep ascent
47. steep descent
48. stop
49. straight prohibited
50. t intersection
51. u turn
52. u turn prohibited
53. unguarded level crossing
54. width limit
55. y intersection

## 3. Licence and redistribution

The project used Kaggle-hosted dataset mirrors. Before redistributing original imagery, annotations, derived datasets, or model weights, check the exact dataset release terms and applicable licences at the source. This repository intentionally does not contain raw dataset files.

## 4. Local layout

Place prepared data under data/processed/ using the paths described in the YAML files under configs/. The contents of data/raw/ and data/processed/ remain local and are excluded from Git.
