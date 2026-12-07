# AI Professor · Deep Learning

MVP web chat RAG bằng tiếng Việt để học về CNN, RNN/LSTM/GRU và một bản đồ ngắn về các hướng hiện đại như ConvNeXt, Transformer và State Space Models. Ứng dụng truy xuất từ corpus Markdown cục bộ, rồi gọi LLM qua API tương thích OpenAI để trả lời kèm nguồn.

## Chạy cục bộ

Yêu cầu Python 3.11+.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Điền Gemini API key vào `LLM_API_KEY` trong `.env`. Mặc định app gọi Google Gemini API qua endpoint tương thích OpenAI với model `gemini-3.5-flash-lite`; có thể đổi model bằng `LLM_MODEL`. Embedding `BAAI/bge-m3` chạy cục bộ và được tải ở lần đầu; cần mạng để tải model và gọi Gemini API. Sau đó ingest corpus và khởi động server:

```powershell
python scripts/ingest.py
uvicorn app.main:app --reload
```

Mở <http://127.0.0.1:8000>. Swagger API có tại `/docs`; health endpoint là `/api/health`.

Lần sau muốn chạy lại app, mở PowerShell và chạy:
cd D:\BIN\Project\Rag
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
Sau đó mở http://127.0.0.1:8000. Dừng app bằng Ctrl+C.

## Thêm tài liệu

Đặt `.md` hoặc `.txt` vào `corpus/`, ưu tiên heading Markdown để chia chunk theo mục, rồi chạy lại `python scripts/ingest.py`. Có thể dùng tài liệu mở hoặc tài liệu bạn có quyền sử dụng. Metadata nguồn hiển thị đường dẫn tương đối và heading. PDF chưa nằm trong MVP: chuyển tài liệu sang Markdown đã kiểm tra trước khi ingest để tránh làm mất công thức/bảng.

## Đánh giá

`evaluation/questions.jsonl` có 30 câu hỏi tham chiếu về retrieval, factuality, citations và từ chối khi ngoài corpus. Hiện đây là bộ đánh giá thủ công; chưa tích hợp runner hoặc tuyên bố đạt ngưỡng chất lượng. Khi đánh giá, kiểm tra riêng: tìm đúng nguồn/section, câu trả lời có căn cứ, trích dẫn hỗ trợ đúng ý, và hành vi không khẳng định SOTA hiện thời khi không có nguồn cập nhật.

## API

- `GET /api/health` → trạng thái dịch vụ.
- `POST /api/chat` với `{"question":"..."}` → `answer` và danh sách `sources` gồm source, section, relevance, citation.

## Giới hạn hiện tại

- Chỉ ingest Markdown và text; chưa hỗ trợ upload, PDF parsing, web/arXiv search, hybrid search, reranker, quiz hoặc lịch sử hội thoại.
- LLM mặc định dùng Google Gemini API (`gemini-3.5-flash-lite`) qua endpoint tương thích OpenAI. Embedding mặc định là `BAAI/bge-m3`, chạy cục bộ.
- Bộ SOTA là nội dung giáo dục tuyển chọn, không phải bảng xếp hạng cập nhật. Corpus hiện khởi đầu với hai ghi chú tổng hợp và liên kết paper.
- Vector store Chroma lưu tại `data/chroma/`; dữ liệu index có thể tái tạo từ corpus bằng lệnh ingest.
