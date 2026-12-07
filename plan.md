# Kế hoạch Side Project: AI Professor Chatbot (RAG)

Xây dựng một chatbot đóng vai trò **Giáo sư AI (AI Professor)** sử dụng kiến trúc RAG (Retrieval-Augmented Generation) để hỗ trợ học tập về AI, Machine Learning, Deep Learning và AI Agents.

---

## 1. Mục tiêu & Độ khả thi
- **Mục tiêu:** Giải thích kiến thức từ trực giác đến toán học/code, trích dẫn nguồn chính xác, và tương tác theo phong cách sư phạm (Socratic method).
- **Độ khả thi:** **Cao.** Hệ sinh thái mã nguồn mở và API hiện tại rất mạnh, có thể hoàn thành bản MVP trong 1–2 cuối tuần.
- **Thách thức cần giải quyết:**
  - Giữ nguyên công thức toán học (LaTeX) và bảng biểu khi parse PDF.
  - Cập nhật kiến thức mới (AI Agents, LLM) bên cạnh nền tảng lý thuyết.
  - Đảm bảo tính sư phạm và trích dẫn nguồn, tránh bịa đặt (hallucination).

---

## 2. Lộ trình kiến trúc (3 giai đoạn)

### Giai đoạn 1: MVP (Standard RAG)
- **Luồng xử lý:** Document Ingestion $\rightarrow$ Chunking $\rightarrow$ Embedding $\rightarrow$ Vector DB $\rightarrow$ Retrieve Top-K $\rightarrow$ LLM Generate.
- **Công cụ gợi ý:** LlamaIndex hoặc LangChain + ChromaDB (local) + Chainlit/Streamlit (hỗ trợ render LaTeX và code).

### Giai đoạn 2: Nâng cao (Advanced RAG)
- **Hybrid Search:** Kết hợp Vector Search (ngữ nghĩa) + BM25 (từ khóa, ký hiệu toán, tên paper).
- **Reranking:** Lấy Top-20 từ Hybrid Search, dùng Reranker lọc lại Top-5 chuẩn nhất.
- **Strict Citation:** Bắt buộc LLM trả lời kèm trích dẫn `[Tên tài liệu - Chương/Trang]`.

### Giai đoạn 3: Agentic RAG (Mở rộng)
- Dùng **LangGraph** hoặc **LlamaIndex Workflows** để phân luồng:
  - *Lý thuyết nền tảng:* Tra cứu trong Corpus sách/giáo trình.
  - *Kiến thức/Paper mới:* Gọi tool **arXiv API** hoặc **Web Search**.
  - *Ôn tập:* Tự động tạo câu hỏi kiểm tra (quiz) sau khi giải thích.

---

## 3. Lựa chọn Model

| Thành phần | Cloud API (Nhanh, nhẹ máy) | Local / Open-source (Miễn phí, cần GPU) |
| :--- | :--- | :--- |
| **LLM** | Gemini 2.5 Flash, GPT-4o-mini, DeepSeek-V3/R1 | Qwen 2.5 / Qwen 3 (7B–14B), Llama 3.x, Gemma 2/3 (qua Ollama) |
| **Embedding** | `text-embedding-3-small`, Gemini Embedding | `BAAI/bge-m3` (mạnh cho cả tiếng Việt & tiếng Anh), `nomic-embed-text` |
| **Reranker** | Cohere Rerank | `BAAI/bge-reranker-v2-m3` |

---

## 4. Nguồn Corpus & Xử lý dữ liệu

### Nguồn dữ liệu chất lượng (Open Access)
1. **Sách giáo trình:** *Dive into Deep Learning (d2l.ai)*, *Deep Learning* (Goodfellow), *Mathematics for Machine Learning*, *Understanding Deep Learning*.
2. **Course Notes & Blog:** Stanford CS229 / CS231n / CS224n, *Lilian Weng's Blog* (`lilianweng.github.io`), Hugging Face Courses.
3. **Papers:** Các bài báo nền tảng trên arXiv (*Attention Is All You Need*, *RAG*, *ReAct*, *LoRA*, *Chain-of-Thought*...) và các bài Survey về AI Agents.

### Lưu ý Ingestion
- **PDF Parser:** Dùng **Docling**, **Marker**, hoặc **LlamaParse** để xuất ra Markdown (giữ nguyên LaTeX và cấu trúc heading). Tránh dùng `PyPDF2`.
- **Chunking:** Dùng Markdown Header Splitter hoặc Semantic Chunking (~500–800 tokens/chunk, overlap ~100 tokens).

---

## 5. Các bước bắt đầu ngay
1. Chọn 1–2 nguồn dữ liệu nhỏ trước (VD: blog Lilian Weng + sách *d2l.ai*).
2. Dựng pipeline Ingestion $\rightarrow$ Vector DB (Chroma/Qdrant) + giao diện **Chainlit**.
3. Viết System Prompt định hình phong cách "Professor" (giải thích từng bước, kèm ví dụ, trích dẫn nguồn).
4. Tạo bộ ~20 câu hỏi test để đánh giá (dùng RAGAS hoặc tự chấm) trước khi tối ưu thêm.
