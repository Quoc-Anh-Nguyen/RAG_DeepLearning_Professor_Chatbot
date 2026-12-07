from __future__ import annotations

import logging
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from app.config import settings
from app.llm import answer
from app.rag import retrieve

app = FastAPI(title=settings.title)
WEB_DIR = Path(__file__).resolve().parent / "web"
logger = logging.getLogger(__name__)


class ChatRequest(BaseModel):
    question: str = Field(min_length=2, max_length=2000)


@app.get("/")
def index() -> FileResponse:
    return FileResponse(WEB_DIR / "index.html")


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/chat")
def chat(payload: ChatRequest) -> dict:
    try:
        matches = retrieve(payload.question)
        if not matches:
            return {
                "answer": "Mình chưa tìm thấy tài liệu đủ liên quan trong corpus để trả lời chắc chắn. Hãy thử hỏi theo chủ đề CNN, RNN/LSTM hoặc bổ sung tài liệu phù hợp.",
                "sources": [],
            }
        selected: list[dict] = []
        context_parts: list[str] = []
        used = 0
        for index, match in enumerate(matches, start=1):
            part = f"[{index}] {match['source']} — {match['section']}\n{match['text']}"
            if used + len(part) > settings.max_context_chars:
                break
            selected.append({**match, "citation": index})
            context_parts.append(part)
            used += len(part)
        response = answer(payload.question, "\n\n".join(context_parts))
        return {"answer": response, "sources": selected}
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception("RAG request failed")
        raise HTTPException(status_code=500, detail="Có lỗi nội bộ khi xử lý câu hỏi. Vui lòng thử lại.") from exc
