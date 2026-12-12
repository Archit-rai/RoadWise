# RoadWise inference demo

The companion application is a Gradio inference UI that loads the two separately trained YOLO11n checkpoints. It does not train models and does not calculate a combined accuracy.

## Inputs and outputs
- Image upload / webcam snapshot.
- Video upload / webcam recording.
- Independent enable switches and confidence thresholds.
- Blue boxes for road damage; green boxes for traffic signs.
- Annotated image/video, class labels, confidence values and per-class counts.

## Kaggle runtime
1. Attach the private model-backup dataset and restore the checkpoints into the Kaggle working directory.
2. Attach/extract the RoadWise demo application.
3. Install dependencies in the notebook kernel: `ultralytics==8.4.233`, `gradio>=5,<6`, `opencv-python-headless`, `pandas`, `pillow`.
4. Install the Linux x86-64 Gradio FRPC binary at `/root/.cache/huggingface/gradio/frpc/frpc_linux_amd64_v0.3` with executable permission if Gradio cannot create a share link.
5. Run `launch_kaggle.py` and open the `https://*.gradio.live` URL. Keep the notebook cell running.

The URL `http://0.0.0.0:7860` is the server bind address inside the runtime; it is not the public browser URL.

## Local Windows runtime
Place the final checkpoints in `models/damage_best.pt` and `models/sign_best.pt`, then use `launch_local.bat`. Windows on this project previously encountered a Code Integrity / Torch DLL loading issue. Do not disable security controls; use Kaggle for the time-critical demo.

## Checkpoints
- Damage: Stage 4 `best.pt`, 5 classes.
- Traffic signs: `best.pt`, 56 classes.

Do not commit weights or datasets to this repository without checking size and redistribution rights. The demo is experimental and is not a certified driver-assistance system.
