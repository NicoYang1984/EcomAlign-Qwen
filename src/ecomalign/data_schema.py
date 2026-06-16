from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


TASK_TYPES = {
    "attribute_extraction",
    "purchase_reasoning",
    "customer_service",
    "cross_lingual_context",
}


@dataclass(frozen=True)
class Product:
    name: str
    brand: str
    price: int
    category: str
    specs: dict[str, str]
    strengths: list[str]
    limits: list[str]


@dataclass(frozen=True)
class EcomExample:
    example_id: str
    task_type: str
    instruction: str
    input: str
    output: str | None = None
    chosen: str | None = None
    rejected: str | None = None
    constraints: list[str] = field(default_factory=list)
    risk_tags: list[str] = field(default_factory=list)
    meta: dict[str, Any] = field(default_factory=dict)

    def to_sft(self) -> dict[str, Any]:
        if self.output is None:
            raise ValueError(f"{self.example_id} has no SFT output")
        return {
            "id": self.example_id,
            "instruction": self.instruction,
            "input": self.input,
            "output": self.output,
            "task_type": self.task_type,
            "constraints": self.constraints,
            "risk_tags": self.risk_tags,
            "meta": self.meta,
        }

    def to_pref(self) -> dict[str, Any]:
        if self.chosen is None or self.rejected is None:
            raise ValueError(f"{self.example_id} has no preference pair")
        return {
            "id": self.example_id,
            "instruction": self.instruction,
            "input": self.input,
            "chosen": self.chosen,
            "rejected": self.rejected,
            "task_type": self.task_type,
            "constraints": self.constraints,
            "risk_tags": self.risk_tags,
            "meta": self.meta,
        }

    def to_eval(self) -> dict[str, Any]:
        prompt = f"{self.instruction}\n\n{self.input}".strip()
        return {
            "id": self.example_id,
            "task_type": self.task_type,
            "prompt": prompt,
            "instruction": self.instruction,
            "input": self.input,
            "reference": self.output or self.chosen or "",
            "constraints": self.constraints,
            "risk_tags": self.risk_tags,
            "meta": self.meta,
        }


def validate_sft_record(record: dict[str, Any]) -> None:
    required = ["instruction", "input", "output", "task_type", "constraints", "risk_tags"]
    missing = [key for key in required if key not in record]
    if missing:
        raise ValueError(f"SFT record missing keys: {missing}")
    if record["task_type"] not in TASK_TYPES:
        raise ValueError(f"unknown task_type: {record['task_type']}")


def validate_pref_record(record: dict[str, Any]) -> None:
    required = ["instruction", "input", "chosen", "rejected", "task_type", "constraints", "risk_tags"]
    missing = [key for key in required if key not in record]
    if missing:
        raise ValueError(f"Preference record missing keys: {missing}")
    if record["task_type"] not in TASK_TYPES:
        raise ValueError(f"unknown task_type: {record['task_type']}")

