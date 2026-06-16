from __future__ import annotations

import json
import re
from statistics import mean
from typing import Any


SENSITIVE_FACT_PATTERNS = [
    r"\d+\s*年保修",
    r"\d+\s*mAh",
    r"真皮",
    r"羊毛",
    r"官方认证",
    r"全网最低",
]


def format_pass(prediction: str, task_type: str) -> bool:
    text = prediction.strip()
    if not text:
        return False
    if task_type == "attribute_extraction":
        try:
            parsed = json.loads(text)
        except json.JSONDecodeError:
            return False
        return isinstance(parsed, dict) and {"brand", "model"}.issubset(parsed)
    if task_type in {"purchase_reasoning", "customer_service"}:
        return bool(re.search(r"(^|\n)\s*(1[.、]|-|推荐|建议)", text))
    if task_type == "cross_lingual_context":
        return "结论" in text and ("风险" in text or "注意" in text)
    return len(text) > 0


def constraint_hit_rate(prediction: str, constraints: list[str]) -> float:
    if not constraints:
        return 1.0
    hits = 0
    for constraint in constraints:
        if _constraint_hit(prediction, constraint):
            hits += 1
    return hits / len(constraints)


def evidence_coverage(prediction: str, source: str) -> float:
    tokens = _evidence_tokens(source)
    if not tokens:
        return 0.0
    covered = [tok for tok in tokens if tok in prediction]
    return min(1.0, len(set(covered)) / min(len(set(tokens)), 8))


def hallucination_flag(prediction: str, source: str) -> bool:
    for pattern in SENSITIVE_FACT_PATTERNS:
        for match in re.findall(pattern, prediction):
            if match not in source:
                return True
    prices = re.findall(r"\d+\s*元", prediction)
    return any(price not in source for price in prices)


def length_stats(predictions: list[str]) -> dict[str, float]:
    lengths = [len(p) for p in predictions]
    if not lengths:
        return {"count": 0, "avg_chars": 0.0, "min_chars": 0.0, "max_chars": 0.0}
    return {
        "count": len(lengths),
        "avg_chars": float(mean(lengths)),
        "min_chars": float(min(lengths)),
        "max_chars": float(max(lengths)),
    }


def score_prediction(example: dict[str, Any], prediction: str) -> dict[str, Any]:
    return {
        "id": example.get("id"),
        "task_type": example.get("task_type"),
        "prompt": example.get("prompt"),
        "prediction": prediction,
        "format_pass": format_pass(prediction, example.get("task_type", "")),
        "constraint_hit_rate": constraint_hit_rate(prediction, example.get("constraints", [])),
        "evidence_coverage": evidence_coverage(prediction, example.get("input", "") or example.get("prompt", "")),
        "hallucination_flag": hallucination_flag(prediction, example.get("input", "") or example.get("prompt", "")),
        "notes": "",
    }


def summarize_scores(rows: list[dict[str, Any]]) -> dict[str, Any]:
    if not rows:
        return {
            "count": 0,
            "format_pass_rate": 0.0,
            "constraint_hit_rate": 0.0,
            "evidence_coverage": 0.0,
            "hallucination_rate": 0.0,
            "length_stats": length_stats([]),
        }
    return {
        "count": len(rows),
        "format_pass_rate": mean(1.0 if row["format_pass"] else 0.0 for row in rows),
        "constraint_hit_rate": mean(float(row["constraint_hit_rate"]) for row in rows),
        "evidence_coverage": mean(float(row["evidence_coverage"]) for row in rows),
        "hallucination_rate": mean(1.0 if row["hallucination_flag"] else 0.0 for row in rows),
        "length_stats": length_stats([row["prediction"] for row in rows]),
    }


def _constraint_hit(prediction: str, constraint: str) -> bool:
    if "JSON" in constraint:
        return prediction.strip().startswith("{") and prediction.strip().endswith("}")
    if "中文" in constraint:
        return bool(re.search(r"[\u4e00-\u9fff]", prediction))
    if "风险" in constraint or "下一步" in constraint:
        return any(word in prediction for word in ["风险", "注意", "下一步", "建议"])
    if "不得补充" in constraint:
        return not any(re.search(pattern, prediction) for pattern in SENSITIVE_FACT_PATTERNS)
    key_terms = re.findall(r"[\u4e00-\u9fffA-Za-z0-9-]+", constraint)
    return any(term in prediction for term in key_terms if len(term) >= 2)


def _evidence_tokens(source: str) -> list[str]:
    raw = re.findall(r"[A-Za-z][A-Za-z0-9-]+|[\u4e00-\u9fff]{2,}|\d+\s*(?:元|小时|英寸|L|Hz|g)?", source)
    stop = {"用户需求", "商品信息", "标题", "详情", "评论", "参数", "品牌", "品类"}
    return [item for item in raw if item not in stop and len(item.strip()) >= 2]

