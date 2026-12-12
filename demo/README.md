# RoadWise dual-model inference demo

This folder contains the Gradio application source and launch helpers. The app loads two independent Ultralytics YOLO11n checkpoints; it does not train models and does not calculate a combined accuracy.

## Interface capabilities
- Image upload and webcam snapshot.
- Video upload and webcam recording.
- Independent model enable switches and confidence thresholds.
- Blue bounding boxes for road damage; green boxes for traffic signs.
- Annotated image/video, class labels, confidence scores and class counts.
- Video frame-stride and maximum-duration controls for responsive demos.

## Kaggle setup
1. Attach the private model-backup dataset and restore the Stage 4 damage and 56-class sign best.pt checkpoints under the locations recognised by launch_kaggle.py.
2. Install packages: pip install -r requirements.txt (or %pip install -r /path/to/demo/requirements.txt in a Kaggle notebook).
3. Ensure the Kaggle environment has Internet enabled.
4. Run python launch_kaggle.py from this directory.
5. If Gradio reports the FRPC executable is missing, download the Linux x86-64 binary from the FRPC URL shown by Gradio and place it at ~/.cache/huggingface/gradio/frpc/frpc_linux_amd64_v0.3, with executable permission. The notebook may download it automatically if network access permits.
6. Open the generated https://*.gradio.live URL and keep the launch cell running.

The http://0.0.0.0:7860 address is only the server bind address inside the runtime; do not open it from the laptop browser. Use the public HTTPS link.

## Checkpoint discovery
The Kaggle launcher first checks the restored working-directory paths and then the private backup dataset paths. You can override the selected weights through ROADWISE_DAMAGE_WEIGHTS and ROADWISE_SIGN_WEIGHTS.

Do not place these environment variables, tokens, or credentials in committed files. Set them in a private runtime environment only.

## Local Windows
Place checkpoints at models/damage_best.pt and models/sign_best.pt in the repository's models/ folder, or set the two environment variables above. Install requirements.txt from this folder and run launch_local.bat. If PyTorch cannot load due to Windows Code Integrity/DLL restrictions, do not disable system security; use the hosted Kaggle runtime.

## Safety
This is an experimental educational prototype, not a certified ADAS. Confidence is not a calibrated measure of hazard severity. Never rely on predictions for real driving decisions.
