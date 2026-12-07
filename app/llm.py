from __future__ import annotations

import json
import urllib.error
import urllib.request

from app.config import settings

SYSTEM_PROMPT = """Bạn là AI Professor dạy Deep Learning bằng tiếng Việt.
Giải thích rõ từ trực giác đến cơ chế/toán học khi tài liệu hỗ trợ; giữ thuật ngữ tiếng Anh trong ngoặc khi hữu ích.
Chỉ dùng CONTEXT làm căn cứ cho dữ kiện về nội dung khóa học. Gắn trích dẫn [Số nguồn] sát với ý được hỗ trợ.
Nếu context không đủ để trả lời, hãy nói rõ điều chưa có trong tài liệu và không tự bịa nguồn.
Phân biệt kết quả đã được tài liệu xác nhận với nhận định/tổng quan. Với câu hỏi SOTA, nhắc rõ kết quả phụ thuộc tác vụ, dữ liệu và thời điểm.
Không khẳng định đã xem web hoặc paper ngoài context."""


def answer(question: str, context: str) -> str:
    if not settings.llm_api_key:
        raise RuntimeError("Chưa cấu hình LLM_API_KEY. Hãy sao chép .env.example thành .env và thêm API key.")
    payload = json.dumps({
        "model": settings.llm_model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"CONTEXT:\n{context}\n\nCÂU HỎI:\n{question}"},
        ],
        "temperature": 0.2,
    }).encode("utf-8")
    request = urllib.request.Request(
        f"{settings.llm_base_url}/chat/completions",
        data=payload,
        headers={"Authorization": f"Bearer {settings.llm_api_key}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=90) as response:
            data = json.loads(response.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"LLM provider trả lỗi HTTP {exc.code}: {detail}") from exc
    except (urllib.error.URLError, TimeoutError) as exc:
        raise RuntimeError(f"Không kết nối được LLM provider: {exc}") from exc
