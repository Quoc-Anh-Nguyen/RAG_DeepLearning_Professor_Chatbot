# Project Context

## Overview

- **Project:** AI Professor · Deep Learning
- **Objective:** Web chat tiếng Việt dạy và tra cứu Deep Learning với câu trả lời dựa trên corpus, có trích dẫn.
- **Stage:** MVP scaffold; chưa xác nhận cài đặt/chạy bởi người dùng.
- **Scope:** CNN, RNN/LSTM/GRU, cùng bản đồ khái niệm ConvNeXt, Transformer, S4/Mamba. Không huấn luyện model.

## Architecture

- FastAPI backend, static web chat, Chroma persistent vector store.
- Embeddings: `BAAI/bge-m3` chạy local.
- Generation: Google Gemini API qua OpenAI-compatible endpoint; model mặc định `gemini-3.5-flash-lite`, cấu hình bằng `.env`.
- Ingestion: Markdown/text, chia theo heading và cửa sổ ký tự có overlap; metadata source/section.
- Current corpus: hai ghi chú biên soạn trong `corpus/`; chưa có giáo trình bên ngoài được ingest.

## Evaluation

- Bộ 30 câu hỏi thủ công tại `evaluation/questions.jsonl`; chưa có số liệu chạy.
- Cần đo retrieval/source correctness, grounded answer quality, citation support, out-of-scope abstention.
- Không có claim benchmark hoặc SOTA hiện thời.

## Decisions and TODOs

- Mặc định UI web đơn giản; trả lời tiếng Việt; Gemini Cloud API; embedding local `BAAI/bge-m3`; không có web search trong MVP.
- **TODO:** bổ sung corpus mở và kiểm tra quyền sử dụng; chạy đánh giá thủ công; xác định tiêu chí chất lượng sau baseline.
- **TODO:** cân nhắc parser PDF, hybrid retrieval hoặc reranker chỉ khi lỗi được bộ câu hỏi chứng minh.
