from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")


@dataclass(frozen=True)
class Settings:
    title: str = os.getenv("APP_TITLE", "AI Professor · Deep Learning")
    llm_base_url: str = os.getenv("LLM_BASE_URL", "https://generativelanguage.googleapis.com/v1beta/openai").rstrip("/")
    llm_api_key: str = os.getenv("LLM_API_KEY", "")
    llm_model: str = os.getenv("LLM_MODEL", "gemini-3.5-flash-lite")
    embedding_model: str = os.getenv("EMBEDDING_MODEL", "BAAI/bge-m3")
    chroma_path: Path = Path(os.getenv("CHROMA_PATH", str(ROOT / "data" / "chroma")))
    corpus_path: Path = Path(os.getenv("CORPUS_PATH", str(ROOT / "corpus")))
    top_k: int = max(1, min(int(os.getenv("TOP_K", "5")), 10))
    min_relevance: float = float(os.getenv("MIN_RELEVANCE", "0.18"))
    max_context_chars: int = max(1000, int(os.getenv("MAX_CONTEXT_CHARS", "18000")))


settings = Settings()
