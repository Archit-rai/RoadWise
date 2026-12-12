"""RoadWise: dual-model road perception demo.

Runs two independent Ultralytics YOLO checkpoints on the same image/video:
- Road damage detector (5 classes)
- Indian traffic-sign detector (56 classes)

This is an inference UI, not a training script or a combined accuracy evaluator.
"""
from __future__ import annotations

import os
import tempfile
import time
from collections import Counter
from pathlib import Path
from typing import Any

import cv2
import gradio as gr
import numpy as np
from PIL import Image
from ultralytics import YOLO

APP_DIR = Path(__file__).resolve().parent
REPO_ROOT = APP_DIR.parent

# Environment variables override defaults. Keep checkpoint files outside source control.
DAMAGE_DEFAULTS = [
    REPO_ROOT / "models" / "damage_best.pt",
    APP_DIR / "models" / "damage_best.pt",
    Path("/kaggle/working/roadwise_runs/roadwise_yolo11n_stage4_640_clean/weights/best.pt"),
    Path("/kaggle/working/ROADWISE_DAMAGE_STAGE4_BACKUP/stage4_training/weights/best.pt"),
]
SIGN_DEFAULTS = [
    REPO_ROOT / "models" / "sign_best.pt",
    APP_DIR / "models" / "sign_best.pt",
    Path("/kaggle/working/roadwise_sign_runs/roadwise_indian_sign_yolo11n_56c_v1/weights/best.pt"),
    Path("/kaggle/working/ROADWISE_SIGN_MODEL_BACKUP/sign_training/weights/best.pt"),
]


def resolve_weight(env_name: str, candidates: list[Path]) -> Path | None:
    configured = os.getenv(env_name, "").strip()
    if configured:
        p = Path(configured).expanduser()
        return p if p.is_file() else None
    for p in candidates:
        if p.is_file():
            return p
    return None


def load_detector(label: str, env_name: str, candidates: list[Path]):
    weight_path = resolve_weight(env_name, candidates)
    if weight_path is None:
        return None, f"{label}: checkpoint not found. Set {env_name} or place the file in models/."
    try:
        detector = YOLO(str(weight_path))
        return detector, f"{label}: loaded `{weight_path}`"
    except Exception as exc:  # keep UI alive and show a useful model-load error
        return None, f"{label}: failed to load `{weight_path}` — {type(exc).__name__}: {exc}"


DAMAGE_MODEL, DAMAGE_STATUS = load_detector("Damage model", "ROADWISE_DAMAGE_WEIGHTS", DAMAGE_DEFAULTS)
SIGN_MODEL, SIGN_STATUS = load_detector("Traffic-sign model", "ROADWISE_SIGN_WEIGHTS", SIGN_DEFAULTS)

# BGR drawing colours (OpenCV): blue for damage, green for traffic signs.
DAMAGE_COLOR = (235, 125, 35)
SIGN_COLOR = (55, 190, 70)


def class_name(model: YOLO, class_id: int) -> str:
    names = model.names
    if isinstance(names, dict):
        return str(names.get(class_id, names.get(str(class_id), f"class_{class_id}")))
    if isinstance(names, (list, tuple)) and 0 <= class_id < len(names):
        return str(names[class_id])
    return f"class_{class_id}"


def infer_one(model: YOLO | None, frame_bgr: np.ndarray, model_label: str,
              color: tuple[int, int, int], conf: float, imgsz: int) -> list[dict[str, Any]]:
    if model is None:
        return []
    prediction = model.predict(source=frame_bgr, conf=float(conf), imgsz=int(imgsz), verbose=False)
    detections: list[dict[str, Any]] = []
    if not prediction:
        return detections
    boxes = prediction[0].boxes
    if boxes is None:
        return detections
    for box in boxes:
        xyxy = box.xyxy[0].detach().cpu().numpy().astype(int).tolist()
        class_id = int(box.cls[0].detach().cpu().item())
        score = float(box.conf[0].detach().cpu().item())
        label = class_name(model, class_id)
        x1, y1, x2, y2 = xyxy
        cv2.rectangle(frame_bgr, (x1, y1), (x2, y2), color, 2)
        caption = f"{model_label}: {label} {score:.2f}"
        font = cv2.FONT_HERSHEY_SIMPLEX
        scale, thickness = 0.48, 1
        (tw, th), baseline = cv2.getTextSize(caption, font, scale, thickness)
        top = max(0, y1 - th - baseline - 6)
        cv2.rectangle(frame_bgr, (x1, top), (x1 + tw + 6, top + th + baseline + 6), color, -1)
        cv2.putText(frame_bgr, caption, (x1 + 3, top + th + 2), font, scale,
                    (255, 255, 255), thickness, cv2.LINE_AA)
        detections.append({
            "model": model_label,
            "class": label,
            "confidence": round(score, 4),
            "x1": x1, "y1": y1, "x2": x2, "y2": y2,
        })
    return detections


def run_frame(frame_bgr: np.ndarray, run_damage: bool, run_sign: bool,
              conf_damage: float, conf_sign: float, imgsz: int):
    output = frame_bgr.copy()
    detections: list[dict[str, Any]] = []
    if run_damage:
        detections.extend(infer_one(DAMAGE_MODEL, output, "DAMAGE", DAMAGE_COLOR, conf_damage, imgsz))
    if run_sign:
        detections.extend(infer_one(SIGN_MODEL, output, "SIGN", SIGN_COLOR, conf_sign, imgsz))
    return output, detections


def make_rows(detections: list[dict[str, Any]]):
    return [[d["model"], d["class"], d["confidence"],
             f'({d["x1"]}, {d["y1"]})–({d["x2"]}, {d["y2"]})'] for d in detections]


def image_inference(image: Image.Image | None, run_damage: bool, run_sign: bool,
                    conf_damage: float, conf_sign: float, imgsz: int):
    if image is None:
        raise gr.Error("Please upload or capture an image first.")
    if not run_damage and not run_sign:
        raise gr.Error("Enable at least one model.")
    if run_damage and DAMAGE_MODEL is None:
        raise gr.Error(DAMAGE_STATUS)
    if run_sign and SIGN_MODEL is None:
        raise gr.Error(SIGN_STATUS)
    rgb = np.asarray(image.convert("RGB"))
    frame_bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    start = time.perf_counter()
    annotated, detections = run_frame(frame_bgr, run_damage, run_sign,
                                      conf_damage, conf_sign, imgsz)
    elapsed = time.perf_counter() - start
    annotated_rgb = cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB)
    counts = Counter((d["model"], d["class"]) for d in detections)
    summary_lines = [f"**Inference time:** {elapsed:.2f} s", f"**Total detections:** {len(detections)}"]
    if run_damage:
        summary_lines.append(f"**Damage detections:** {sum(v for (m, _), v in counts.items() if m == 'DAMAGE')}")
    if run_sign:
        summary_lines.append(f"**Traffic-sign detections:** {sum(v for (m, _), v in counts.items() if m == 'SIGN')}")
    if counts:
        summary_lines.append("**Class counts:** " + "; ".join(f"{m} / {c}: {n}" for (m, c), n in sorted(counts.items())))
    else:
        summary_lines.append("No detections above the selected confidence thresholds.")
    return annotated_rgb, "\n\n".join(summary_lines), make_rows(detections)


def video_inference(video_path: str | None, run_damage: bool, run_sign: bool,
                    conf_damage: float, conf_sign: float, imgsz: int,
                    frame_stride: int, max_seconds: int, progress=gr.Progress()):
    if not video_path:
        raise gr.Error("Please upload a video or record one with the webcam.")
    if not run_damage and not run_sign:
        raise gr.Error("Enable at least one model.")
    if run_damage and DAMAGE_MODEL is None:
        raise gr.Error(DAMAGE_STATUS)
    if run_sign and SIGN_MODEL is None:
        raise gr.Error(SIGN_STATUS)

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise gr.Error("Could not open this video. Try MP4 (H.264) or MOV.")
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    if width <= 0 or height <= 0:
        cap.release()
        raise gr.Error("The video has invalid dimensions.")

    duration = total_frames / fps if total_frames > 0 else 0
    allowed_frames = total_frames
    if max_seconds > 0:
        allowed_frames = min(total_frames, int(max_seconds * fps)) if total_frames else 0
    if allowed_frames and allowed_frames < total_frames:
        note = f"Processing capped at {max_seconds} seconds for a responsive demo."
    else:
        note = ""

    fd, out_path_str = tempfile.mkstemp(prefix="roadwise_annotated_", suffix=".mp4")
    os.close(fd)
    out_path = Path(out_path_str)
    writer = cv2.VideoWriter(str(out_path), cv2.VideoWriter_fourcc(*"mp4v"), fps, (width, height))
    if not writer.isOpened():
        cap.release()
        raise gr.Error("Could not create the annotated MP4 output on this runtime.")

    all_counts = Counter()
    conf_sums = Counter()
    seen_detections = 0
    processed = 0
    frame_index = 0
    infer_seconds = 0.0
    stride = max(1, int(frame_stride))
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            if allowed_frames and frame_index >= allowed_frames:
                break
            if frame_index % stride == 0:
                t0 = time.perf_counter()
                annotated, detections = run_frame(frame, run_damage, run_sign,
                                                  conf_damage, conf_sign, imgsz)
                infer_seconds += time.perf_counter() - t0
                processed += 1
                for d in detections:
                    key = (d["model"], d["class"])
                    all_counts[key] += 1
                    conf_sums[key] += d["confidence"]
                seen_detections += len(detections)
                frame_to_write = annotated
            else:
                frame_to_write = frame
            writer.write(frame_to_write)
            frame_index += 1
            if total_frames:
                progress(min(frame_index / min(total_frames, allowed_frames or total_frames), 1.0),
                         desc=f"Processing video: {frame_index} frames")
    finally:
        cap.release()
        writer.release()

    rows = []
    for (model_name, cls_name), count in sorted(all_counts.items()):
        rows.append([model_name, cls_name, count, round(conf_sums[(model_name, cls_name)] / count, 3)])
    output_duration = frame_index / fps if fps else 0
    summary = [
        f"**Video duration processed:** {output_duration:.1f} s (source: {duration:.1f} s)",
        f"**Frames written:** {frame_index:,} | **Frames inferred:** {processed:,} (stride {stride})",
        f"**Detections across inferred frames:** {seen_detections:,}",
        f"**Total model inference time:** {infer_seconds:.2f} s",
    ]
    if note:
        summary.append(f"_{note}_")
    if not all_counts:
        summary.append("No detections above the selected confidence thresholds.")
    return str(out_path), "\n\n".join(summary), rows


with gr.Blocks(title="RoadWise | Road Perception Demo", theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        "# 🛣️ RoadWise — AI Road Perception Demo\n"
        "Detect **road damage** and **Indian traffic signs** using two separately trained YOLO11n models. "
        "Choose an image, video, or webcam recording and run either or both detectors."
    )
    with gr.Accordion("Model status", open=True):
        gr.Markdown(DAMAGE_STATUS)
        gr.Markdown(SIGN_STATUS)
        gr.Markdown("**Colour key:** 🟦 Damage detections · 🟩 Traffic-sign detections")
    with gr.Row():
        run_damage = gr.Checkbox(value=True, label="Enable road-damage model (5 classes)")
        run_sign = gr.Checkbox(value=True, label="Enable traffic-sign model (56 classes)")
    with gr.Row():
        conf_damage = gr.Slider(0.05, 0.90, value=0.25, step=0.05, label="Damage confidence threshold")
        conf_sign = gr.Slider(0.05, 0.90, value=0.25, step=0.05, label="Traffic-sign confidence threshold")
        imgsz = gr.Dropdown(choices=[640, 800], value=640, label="Inference image size")
    with gr.Tabs():
        with gr.Tab("Image / Webcam snapshot"):
            with gr.Row():
                image_input = gr.Image(type="pil", sources=["upload", "webcam"], label="Input image")
                image_output = gr.Image(type="numpy", label="Annotated output")
            image_button = gr.Button("Run both models", variant="primary")
            image_summary = gr.Markdown()
            image_table = gr.Dataframe(headers=["Model", "Class", "Confidence", "Bounding box"],
                                       datatype=["str", "str", "number", "str"],
                                       label="Image detections", interactive=False)
            image_button.click(
                image_inference,
                inputs=[image_input, run_damage, run_sign, conf_damage, conf_sign, imgsz],
                outputs=[image_output, image_summary, image_table],
            )
        with gr.Tab("Video / Webcam recording"):
            video_input = gr.Video(sources=["upload", "webcam"], label="Input video")
            with gr.Row():
                frame_stride = gr.Slider(1, 5, value=1, step=1, label="Infer every Nth frame (1 = every frame)")
                max_seconds = gr.Slider(10, 180, value=60, step=10, label="Maximum seconds to process")
            video_button = gr.Button("Process video with both models", variant="primary")
            video_output = gr.Video(label="Annotated RoadWise output")
            video_summary = gr.Markdown()
            video_table = gr.Dataframe(headers=["Model", "Class", "Instances", "Mean confidence"],
                                       datatype=["str", "str", "number", "number"],
                                       label="Video detection summary", interactive=False)
            video_button.click(
                video_inference,
                inputs=[video_input, run_damage, run_sign, conf_damage, conf_sign, imgsz,
                        frame_stride, max_seconds],
                outputs=[video_output, video_summary, video_table],
            )
    gr.Markdown(
        "---\n"
        "**Evaluation note:** the two models were trained and evaluated on different datasets and label spaces. "
        "This UI demonstrates joint inference on the same media; it does not calculate a combined accuracy or mAP."
    )

if __name__ == "__main__":
    demo.queue(max_size=8).launch(
        server_name=os.getenv("ROADWISE_SERVER_NAME", "0.0.0.0"),
        server_port=int(os.getenv("ROADWISE_SERVER_PORT", "7860")),
        share=os.getenv("ROADWISE_SHARE", "0").lower() in {"1", "true", "yes"},
        show_error=True,
    )
