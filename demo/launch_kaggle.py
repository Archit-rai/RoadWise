"""Launch RoadWise Gradio demo in Kaggle using restored model checkpoints."""
from pathlib import Path
import os
import runpy

ROOT = Path(__file__).resolve().parent


def find_first(paths):
    for value in paths:
        p = Path(value)
        if p.is_file():
            return p
    return None


damage = find_first([
    "/kaggle/working/roadwise_runs/roadwise_yolo11n_stage4_640_clean/weights/best.pt",
    "/kaggle/working/ROADWISE_DAMAGE_STAGE4_BACKUP/stage4_training/weights/best.pt",
    "/kaggle/input/datasets/atri317/dataset-of-mine/ROADWISE_DAMAGE_STAGE4_BACKUP/stage4_training/weights/best.pt",
])
sign = find_first([
    "/kaggle/working/roadwise_sign_runs/roadwise_indian_sign_yolo11n_56c_v1/weights/best.pt",
    "/kaggle/working/ROADWISE_SIGN_MODEL_BACKUP/sign_training/weights/best.pt",
    "/kaggle/input/datasets/atri317/dataset-of-mine/ROADWISE_SIGN_MODEL_BACKUP/sign_training/weights/best.pt",
])

if damage is None or sign is None:
    raise FileNotFoundError(
        "Could not locate both checkpoints. Restore the model backup dataset first.\n"
        f"Damage found: {damage}\nSign found: {sign}"
    )

os.environ["ROADWISE_DAMAGE_WEIGHTS"] = str(damage)
os.environ["ROADWISE_SIGN_WEIGHTS"] = str(sign)
os.environ["ROADWISE_SHARE"] = "1"
os.environ.setdefault("ROADWISE_SERVER_NAME", "0.0.0.0")

print("Damage checkpoint:", damage)
print("Sign checkpoint:", sign)
print("Launching RoadWise demo. Wait for the public Gradio URL in the cell output.")
runpy.run_path(str(ROOT / "app.py"), run_name="__main__")
