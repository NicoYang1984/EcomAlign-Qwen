#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

import yaml


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--model-path", default=None)
    parser.add_argument("--adapter-path", default=None)
    parser.add_argument("--output-dir", default=None)
    args = parser.parse_args()

    src = Path(args.src)
    out = Path(args.out)
    with src.open("r", encoding="utf-8") as f:
        cfg: dict[str, Any] = yaml.safe_load(f)
    if args.model_path:
        cfg["model_name_or_path"] = args.model_path
    if args.adapter_path:
        cfg["adapter_name_or_path"] = args.adapter_path
    if args.output_dir:
        cfg["output_dir"] = args.output_dir
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as f:
        yaml.safe_dump(cfg, f, allow_unicode=True, sort_keys=False)
    print(out)


if __name__ == "__main__":
    main()
