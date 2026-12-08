from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def _query_local(question: str) -> dict[str, Any]:
    from app.main import ChatRequest, chat

    return chat(ChatRequest(question=question))


def _query_api(api_url: str, question: str, timeout: float = 60.0) -> dict[str, Any]:
    data = json.dumps({"question": question}, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        api_url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code}: {body}") from exc


def _format_sources(raw_sources: list[dict[str, Any]]) -> list[dict[str, Any]]:
    formatted: list[dict[str, Any]] = []
    for item in raw_sources:
        entry: dict[str, Any] = {}
        for key in ("citation", "source", "section", "score"):
            if key in item:
                entry[key] = item[key]
        formatted.append(entry or item)
    return formatted


def _has_source_hit(sources: list[dict[str, Any]], reference_sources: list[str]) -> bool:
    if not reference_sources:
        return False
    ref_set = set(reference_sources)
    for item in sources:
        src = str(item.get("source", ""))
        if src in ref_set or Path(src).name in ref_set:
            return True
    return False


def main() -> None:
    parser = argparse.ArgumentParser(description="Run RAG evaluation over questions.jsonl")
    parser.add_argument(
        "--questions",
        type=Path,
        default=ROOT / "evaluation" / "questions.jsonl",
        help="Path to input questions JSONL file",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "evaluation" / "answers.jsonl",
        help="Path to output answers JSONL file",
    )
    parser.add_argument(
        "--api-url",
        type=str,
        default="",
        help="Optional /api/chat URL (if omitted, calls app.main.chat directly)",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Optional max number of questions to run (0 = all)",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=0.0,
        help="Optional delay in seconds between questions",
    )
    parser.add_argument(
        "--retry-failed",
        action="store_true",
        help="Only re-run questions that failed in the existing output file",
    )
    args = parser.parse_args()

    if args.retry_failed:
        if not args.output.exists():
            raise SystemExit(f"Output file not found for --retry-failed: {args.output}")
        records = [
            json.loads(line)
            for line in args.output.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        failed_indices = [i for i, r in enumerate(records) if r.get("error") or not r.get("answer")]
        total_retry = len(failed_indices)
        if total_retry == 0:
            print("No failed questions found to retry.")
            return

        retried_ok = 0
        retried_fail = 0
        for pos, rec_idx in enumerate(failed_indices, start=1):
            rec = records[rec_idx]
            qid = rec.get("id", f"Q{rec_idx + 1}")
            question = rec["question"]
            ref_sources = rec.get("reference_sources", [])
            t0 = time.perf_counter()
            try:
                resp = _query_api(args.api_url, question) if args.api_url else _query_local(question)
                elapsed = time.perf_counter() - t0
                sources = _format_sources(resp.get("sources", []))
                rec["answer"] = resp.get("answer", "")
                rec["sources"] = sources
                rec.pop("error", None)
                hit = _has_source_hit(sources, ref_sources)
                retried_ok += 1
                print(f"[retry {pos}/{total_retry}] {qid} - OK ({elapsed:.2f}s, hit={hit})")
            except Exception as exc:
                elapsed = time.perf_counter() - t0
                rec["error"] = str(exc)
                retried_fail += 1
                print(f"[retry {pos}/{total_retry}] {qid} - FAILED ({elapsed:.2f}s): {exc}")

            if args.delay > 0 and pos < total_retry:
                time.sleep(args.delay)

        args.output.write_text(
            "\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n",
            encoding="utf-8",
        )
        print(
            json.dumps(
                {
                    "retried": total_retry,
                    "succeeded": retried_ok,
                    "failed": retried_fail,
                    "output": str(args.output),
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return

    if not args.questions.exists():
        raise SystemExit(f"Questions file not found: {args.questions}")

    questions = [
        json.loads(line)
        for line in args.questions.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    if args.limit > 0:
        questions = questions[: args.limit]

    args.output.parent.mkdir(parents=True, exist_ok=True)

    succeeded = 0
    failed = 0
    source_hits = 0
    total = len(questions)

    with args.output.open("w", encoding="utf-8") as out_f:
        for idx, item in enumerate(questions, start=1):
            qid = item.get("id", f"Q{idx}")
            question = item["question"]
            ref_sources = item.get("sources", [])
            t0 = time.perf_counter()

            record: dict[str, Any] = {
                "id": qid,
                "question": question,
                "answer": "",
                "sources": [],
                "reference_sources": ref_sources,
            }

            try:
                resp = _query_api(args.api_url, question) if args.api_url else _query_local(question)
                elapsed = time.perf_counter() - t0
                sources = _format_sources(resp.get("sources", []))
                record["answer"] = resp.get("answer", "")
                record["sources"] = sources

                hit = _has_source_hit(sources, ref_sources)
                if hit:
                    source_hits += 1
                succeeded += 1
                print(f"[{idx}/{total}] {qid} - OK ({elapsed:.2f}s, hit={hit})")
            except Exception as exc:
                elapsed = time.perf_counter() - t0
                record["error"] = str(exc)
                failed += 1
                print(f"[{idx}/{total}] {qid} - FAILED ({elapsed:.2f}s): {exc}")

            out_f.write(json.dumps(record, ensure_ascii=False) + "\n")
            out_f.flush()

            if args.delay > 0 and idx < total:
                time.sleep(args.delay)

    print(
        json.dumps(
            {
                "total": total,
                "succeeded": succeeded,
                "failed": failed,
                "source_hits": source_hits,
                "output": str(args.output),
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
