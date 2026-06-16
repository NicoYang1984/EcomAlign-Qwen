from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any


@dataclass
class GenerationConfig:
    model: str
    base_url: str | None = None
    api_key: str = "EMPTY"
    max_tokens: int = 512
    temperature: float = 0.2
    timeout: int = 120


class ModelClient:
    def generate(self, prompt: str) -> str:
        raise NotImplementedError


class ReferenceClient(ModelClient):
    """Offline fallback that returns the reference answer for framework validation."""

    def __init__(self, examples_by_prompt: dict[str, str]):
        self.examples_by_prompt = examples_by_prompt

    def generate(self, prompt: str) -> str:
        return self.examples_by_prompt.get(prompt, "")


class OpenAICompatibleClient(ModelClient):
    def __init__(self, config: GenerationConfig):
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise RuntimeError("openai package is required for server evaluation") from exc
        self.config = config
        self.client = OpenAI(
            base_url=config.base_url or os.environ.get("OPENAI_BASE_URL", "http://localhost:8000/v1"),
            api_key=config.api_key,
            timeout=config.timeout,
        )

    def generate(self, prompt: str) -> str:
        response: Any = self.client.chat.completions.create(
            model=self.config.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=self.config.max_tokens,
            temperature=self.config.temperature,
        )
        return response.choices[0].message.content or ""


class TransformersClient(ModelClient):
    def __init__(self, model_name_or_path: str, adapter_name_or_path: str | None = None, max_new_tokens: int = 512):
        try:
            import torch
            from peft import PeftModel
            from transformers import AutoModelForCausalLM, AutoTokenizer
        except ImportError as exc:
            raise RuntimeError("transformers, torch and peft are required for local generation") from exc
        self.tokenizer = AutoTokenizer.from_pretrained(model_name_or_path, trust_remote_code=True)
        dtype = torch.bfloat16 if torch.cuda.is_available() else torch.float32
        self.model = AutoModelForCausalLM.from_pretrained(
            model_name_or_path,
            trust_remote_code=True,
            torch_dtype=dtype,
            device_map="auto" if torch.cuda.is_available() else None,
        )
        if adapter_name_or_path:
            self.model = PeftModel.from_pretrained(self.model, adapter_name_or_path)
        self.max_new_tokens = max_new_tokens

    def generate(self, prompt: str) -> str:
        inputs = self.tokenizer(prompt, return_tensors="pt").to(self.model.device)
        output_ids = self.model.generate(**inputs, max_new_tokens=self.max_new_tokens, do_sample=False)
        generated = output_ids[0][inputs["input_ids"].shape[-1]:]
        return self.tokenizer.decode(generated, skip_special_tokens=True).strip()


def build_client(
    backend: str,
    model: str,
    examples: list[dict[str, Any]] | None = None,
    base_url: str | None = None,
    adapter: str | None = None,
    max_tokens: int = 512,
) -> ModelClient:
    if backend == "reference":
        return ReferenceClient({item["prompt"]: item.get("reference", "") for item in examples or []})
    if backend == "openai":
        return OpenAICompatibleClient(GenerationConfig(model=model, base_url=base_url, max_tokens=max_tokens))
    if backend == "transformers":
        return TransformersClient(model, adapter_name_or_path=adapter, max_new_tokens=max_tokens)
    raise ValueError(f"unknown backend: {backend}")

