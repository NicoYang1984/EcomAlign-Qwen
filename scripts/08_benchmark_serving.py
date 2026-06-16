#!/usr/bin/env python3
from __future__ import annotations

import argparse
import asyncio
import json
import statistics
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]


def load_prompts(path: Path, limit: int | None) -> list[str]:
    prompts = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            prompts.append(json.loads(line)["prompt"])
        if limit and len(prompts) >= limit:
            break
    return prompts


def request_once(base_url: str, model: str, prompt: str, max_tokens: int, timeout: int) -> dict:
    started = time.perf_counter()
    try:
        resp = requests.post(
            f"{base_url.rstrip('/')}/chat/completions",
            headers={"Content-Type": "application/json"},
            json={
                "model": model,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.2,
                "max_tokens": max_tokens,
            },
            timeout=timeout,
        )
        latency = time.perf_counter() - started
        resp.raise_for_status()
        data = resp.json()
        text = data["choices"][0]["message"]["content"] or ""
        usage = data.get("usage") or {}
        return {
            "ok": True,
            "latency": latency,
            "output_chars": len(text),
            "total_tokens": usage.get("total_tokens", 0),
            "output_tokens": usage.get("completion_tokens", 0),
            "error": "",
        }
    except Exception as exc:
        return {
            "ok": False,
            "latency": time.perf_counter() - started,
            "output_chars": 0,
            "total_tokens": 0,
            "output_tokens": 0,
            "error": str(exc),
        }


async def run_benchmark(args: argparse.Namespace) -> dict:
    prompts = load_prompts(Path(args.input), args.limit)
    sem = asyncio.Semaphore(args.concurrency)

    async def one(prompt: str) -> dict:
        async with sem:
            return await asyncio.to_thread(request_once, args.base_url, args.model, prompt, args.max_tokens, args.timeout)

    started = time.perf_counter()
    results = await asyncio.gather(*(one(prompt) for prompt in prompts))
    elapsed = time.perf_counter() - started
    successes = [item for item in results if item["ok"]]
    latencies = [item["latency"] for item in successes]
    p50 = statistics.median(latencies) if latencies else 0.0
    p95 = statistics.quantiles(latencies, n=20)[18] if len(latencies) >= 20 else (max(latencies) if latencies else 0.0)
    total_tokens = sum(item["total_tokens"] for item in successes)
    output_tokens = sum(item["output_tokens"] for item in successes)
    return {
        "base_url": args.base_url,
        "model": args.model,
        "request_count": len(prompts),
        "success_count": len(successes),
        "error_count": len(results) - len(successes),
        "qps": len(successes) / elapsed if elapsed > 0 else 0.0,
        "total_tokens_per_s": total_tokens / elapsed if elapsed > 0 else 0.0,
        "output_tokens_per_s": output_tokens / elapsed if elapsed > 0 else 0.0,
        "p50_latency_s": p50,
        "p95_latency_s": p95,
        "average_output_length_chars": statistics.mean([item["output_chars"] for item in successes]) if successes else 0.0,
        "elapsed_s": elapsed,
        "errors": [item["error"] for item in results if item["error"]][:5],
    }


def write_markdown(path: Path, result: dict) -> None:
    lines = [
        "# Serving Benchmark",
        "",
        f"- Base URL: `{result['base_url']}`",
        f"- Model: `{result['model']}`",
        f"- Requests: {result['request_count']}",
        f"- Success: {result['success_count']}",
        f"- Errors: {result['error_count']}",
        f"- QPS: {result['qps']:.3f}",
        f"- Total tokens/s: {result['total_tokens_per_s']:.3f}",
        f"- Output tokens/s: {result['output_tokens_per_s']:.3f}",
        f"- P50 latency: {result['p50_latency_s']:.3f}s",
        f"- P95 latency: {result['p95_latency_s']:.3f}s",
        f"- Average output chars: {result['average_output_length_chars']:.1f}",
        "",
    ]
    if result["errors"]:
        lines.extend(["## Sample Errors", ""])
        lines.extend(f"- {err}" for err in result["errors"])
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://localhost:8000/v1")
    parser.add_argument("--model", default="ecom_sft")
    parser.add_argument("--input", default=str(ROOT / "data" / "processed" / "eval_set.jsonl"))
    parser.add_argument("--concurrency", type=int, default=8)
    parser.add_argument("--limit", type=int, default=100)
    parser.add_argument("--out", default=str(ROOT / "reports" / "serving_benchmark.json"))
    parser.add_argument("--max-tokens", type=int, default=512)
    parser.add_argument("--timeout", type=int, default=120)
    args = parser.parse_args()

    result = asyncio.run(run_benchmark(args))
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_markdown(ROOT / "reports" / "serving_benchmark.md", result)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

