#!/usr/bin/env python3
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "configs" / "dataset_info.json"
TARGET = ROOT / "data" / "processed" / "dataset_info.json"


def main() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    data = json.loads(CONFIG.read_text(encoding="utf-8"))
    required_files = [item["file_name"] for item in data.values()]
    missing = [name for name in required_files if not (TARGET.parent / name).exists()]
    shutil.copyfile(CONFIG, TARGET)
    print(f"Registered datasets in {TARGET}")
    if missing:
        print("Missing data files:", ", ".join(missing))
    else:
        print("All registered data files exist.")


if __name__ == "__main__":
    main()

