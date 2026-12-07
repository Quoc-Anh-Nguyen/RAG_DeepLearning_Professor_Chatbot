from __future__ import annotations

import hashlib
import re
from pathlib import Path
from typing import Any

import chromadb
from sentence_transformers import SentenceTransformer

from app.config import settings

_client: chromadb.PersistentClient | None = None
_collection: Any = None
_encoder: SentenceTransformer | None = None


def _resources() -> tuple[Any, SentenceTransformer]:
    global _client, _collection, _encoder
    if _client is None:
        settings.chroma_path.mkdir(parents=True, exist_ok=True)
        _client = chromadb.PersistentClient(path=str(settings.chroma_path))
        _collection = _client.get_or_create_collection(
            name="deep_learning_knowledge",
            metadata={"hnsw:space": "cosine"},
        )
    if _encoder is None:
        _encoder = SentenceTransformer(settings.embedding_model)
    return _collection, _encoder


def _split_markdown(text: str, max_chars: int = 1200, overlap: int = 180) -> list[tuple[str, str]]:
    """Split on headings first, then bounded character windows, preserving section labels."""
    sections: list[tuple[str, str]] = []
    heading = "Tài liệu"
    body: list[str] = []
    for line in text.splitlines():
        if line.startswith("#"):
            if "\n".join(body).strip():
                sections.append((heading, "\n".join(body).strip()))
            heading = line.lstrip("# ").strip() or "Tài liệu"
            body = []
        else:
            body.append(line)
    if "\n".join(body).strip():
        sections.append((heading, "\n".join(body).strip()))

    chunks: list[tuple[str, str]] = []
    for section, content in sections:
        if len(content) <= max_chars:
            chunks.append((section, content))
            continue
        start = 0
        while start < len(content):
            end = min(start + max_chars, len(content))
            if end < len(content):
                boundary = content.rfind("\n", start + max_chars // 2, end)
                if boundary > start:
                    end = boundary
            piece = content[start:end].strip()
            if piece:
                chunks.append((section, piece))
            if end >= len(content):
                break
            start = max(start + 1, end - overlap)
    return chunks


def ingest_file(path: Path, source_root: Path | None = None) -> int:
    if path.suffix.lower() not in {".md", ".txt"}:
        return 0
    text = path.read_text(encoding="utf-8-sig").strip()
    if not text:
        return 0
    root = source_root or settings.corpus_path
    try:
        source = path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        source = path.name
    chunks = _split_markdown(text)
    if not chunks:
        return 0

    collection, encoder = _resources()
    ids = [hashlib.sha256(f"{source}\0{i}\0{body}".encode()).hexdigest() for i, (_, body) in enumerate(chunks)]
    documents = [f"passage: {heading}\n{body}" for heading, body in chunks]
    embeddings = encoder.encode(documents, normalize_embeddings=True).tolist()
    metadatas = [{"source": source, "section": heading} for heading, _ in chunks]
    collection.upsert(ids=ids, documents=documents, embeddings=embeddings, metadatas=metadatas)
    # Re-ingestion must remove obsolete chunks for this file, otherwise edited
    # documents leave stale passages searchable indefinitely.
    existing = collection.get(where={"source": source}, include=["metadatas"])
    stale_ids = sorted(set(existing["ids"]) - set(ids))
    if stale_ids:
        collection.delete(ids=stale_ids)
    return len(chunks)


def ingest_corpus(path: Path | None = None) -> dict[str, int]:
    root = path or settings.corpus_path
    if not root.exists():
        raise FileNotFoundError(f"Corpus folder not found: {root}")
    counts: dict[str, int] = {}
    for file in sorted(root.rglob("*")):
        if file.is_file() and file.suffix.lower() in {".md", ".txt"}:
            counts[file.relative_to(root).as_posix()] = ingest_file(file, root)
    return counts


def retrieve(question: str) -> list[dict[str, Any]]:
    collection, encoder = _resources()
    if collection.count() == 0:
        return []
    query_embedding = encoder.encode([f"query: {question}"], normalize_embeddings=True).tolist()
    result = collection.query(
        query_embeddings=query_embedding,
        n_results=min(settings.top_k, collection.count()),
        include=["documents", "metadatas", "distances"],
    )
    matches: list[dict[str, Any]] = []
    for document, metadata, distance in zip(
        result["documents"][0], result["metadatas"][0], result["distances"][0]
    ):
        relevance = max(0.0, 1.0 - float(distance))
        if relevance < settings.min_relevance:
            continue
        matches.append({
            "text": re.sub(r"^passage: [^\n]*\n", "", document),
            "source": metadata["source"],
            "section": metadata["section"],
            "relevance": round(relevance, 3),
        })
    return matches
