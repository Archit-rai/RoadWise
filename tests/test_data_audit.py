from pathlib import Path

import pytest

from roadwise.data.audit import inventory_dataset


def test_inventory_counts_files(tmp_path: Path) -> None:
    (tmp_path / "image1.jpg").write_bytes(b"not-a-real-image")
    (tmp_path / "image2.PNG").write_bytes(b"not-a-real-image")
    (tmp_path / "label.xml").write_text("<annotation />", encoding="utf-8")
    (tmp_path / "notes.md").write_text("notes", encoding="utf-8")

    result = inventory_dataset(tmp_path)

    assert result["total_files"] == 4
    assert result["image_files"] == 2
    assert result["candidate_annotation_files"] == 1


def test_inventory_rejects_missing_directory(tmp_path: Path) -> None:
    missing = tmp_path / "does-not-exist"

    with pytest.raises(FileNotFoundError):
        inventory_dataset(missing)
