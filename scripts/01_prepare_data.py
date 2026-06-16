#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ecomalign.data_builder import build_eval_examples, build_preference_examples, build_sft_examples
from ecomalign.data_schema import validate_pref_record, validate_sft_record


def write_json(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["smoke", "full"], default="smoke")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--out-dir", default=str(ROOT / "data" / "processed"))
    args = parser.parse_args()

    if args.mode == "smoke":
        sft_n, pref_n, eval_n = 40, 20, 40
    else:
        sft_n, pref_n, eval_n = 1200, 400, 200

    out_dir = Path(args.out_dir)
    sft_rows = build_sft_examples(sft_n, args.seed)
    pref_rows = build_preference_examples(pref_n, args.seed)
    eval_rows = build_eval_examples(eval_n, args.seed)

    for row in sft_rows:
        validate_sft_record(row)
    for row in pref_rows:
        validate_pref_record(row)

    split = max(1, int(len(sft_rows) * 0.9))
    pref_split = max(1, int(len(pref_rows) * 0.9))
    write_json(out_dir / "ecom_sft_train.json", sft_rows[:split])
    write_json(out_dir / "ecom_sft_eval.json", sft_rows[split:])
    write_json(out_dir / "ecom_pref_train.json", pref_rows[:pref_split])
    write_json(out_dir / "ecom_pref_eval.json", pref_rows[pref_split:])
    write_jsonl(out_dir / "eval_set.jsonl", eval_rows)

    summary = {
        "mode": args.mode,
        "seed": args.seed,
        "sft_train": len(sft_rows[:split]),
        "sft_eval": len(sft_rows[split:]),
        "pref_train": len(pref_rows[:pref_split]),
        "pref_eval": len(pref_rows[pref_split:]),
        "eval": len(eval_rows),
    }
    write_json(out_dir / "data_summary.json", [summary])
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

