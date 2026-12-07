from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.config import settings  # noqa: E402
from app.rag import ingest_corpus  # noqa: E402


if __name__ == "__main__":
    try:
        counts = ingest_corpus(settings.corpus_path)
    except FileNotFoundError as exc:
        raise SystemExit(str(exc)) from exc
    total = sum(counts.values())
    print(json.dumps({"documents": counts, "chunks": total}, ensure_ascii=False, indent=2))
    if total == 0:
        raise SystemExit("No Markdown or text chunks found. Add .md or .txt files to the corpus folder.")
