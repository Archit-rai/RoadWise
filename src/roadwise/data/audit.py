"""Create a basic file inventory for a local dataset directory.

This is an initial inventory only. It does not validate image integrity,
parse annotations, check class IDs, or determine whether dataset splits leak.
Run after installing the project in editable mode:

    pip install -e .
    python -m roadwise.data.audit --root data/raw
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
ANNOTATION_EXTENSIONS = {".xml", ".json", ".txt", ".csv"}


def inventory_dataset(root: Path) -> dict[str, Any]:
    """Count files and common image/annotation extensions under *root*."""
    root = root.expanduser().resolve()
    if not root.exists():
        raise FileNotFoundError(f"Dataset directory does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"Dataset path is not a directory: {root}")

    extension_counts: Counter[str] = Counter()
    total_files = 0

    for path in root.rglob("*"):
        if path.is_file():
            total_files += 1
            extension = path.suffix.lower() or "[no extension]"
            extension_counts[extension] += 1

    image_count = sum(extension_counts[ext] for ext in IMAGE_EXTENSIONS)
    annotation_count = sum(
        extension_counts[ext] for ext in ANNOTATION_EXTENSIONS
    )

    return {
        "dataset_root": str(root),
        "total_files": total_files,
        "image_files": image_count,
        "candidate_annotation_files": annotation_count,
        "extension_counts": dict(sorted(extension_counts.items())),
        "scope_note": (
            "Counts only. Image integrity, annotation correctness, "
            "class mapping, and split leakage are not validated."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Count files in a local RoadWise dataset directory."
    )
    parser.add_argument(
        "--root",
        type=Path,
        required=True,
        help="Path to the local dataset directory.",
    )
    args = parser.parse_args()
    print(json.dumps(inventory_dataset(args.root), indent=2))


if __name__ == "__main__":
    main()
