# 🧠 RAGbit — Fullstack RAG Application

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![LanceDB](https://img.shields.io/badge/LanceDB-Vector_DB-8A2BE2?style=for-the-badge)
![Gemini](https://img.shields.io/badge/Gemini_API-LLM-4285F4?style=for-the-badge&logo=google&logoColor=white)

**A production-ready Retrieval-Augmented Generation (RAG) system — ask questions, get AI-powered answers grounded in your own documents.**

[Features](#-features) · [Architecture](#-how-it-works) · [Setup](#-getting-started) · [Demo](#-demo) · [Roadmap](#-future-improvements)

</div>

---

## 📌 Overview

**RAGbit** is a fullstack RAG application that lets you upload PDF documents and query them using natural language. It combines semantic search over a vector database with a large language model to return accurate, source-attributed answers — no hallucinations from thin air.

> Built for developers who want a clean, extensible RAG baseline they can actually understand and build on.

---

## ✨ Features

- 🔍 **Semantic Search** — retrieves the most relevant document chunks using vector similarity
- 🗄️ **LanceDB Vector Store** — fast, embedded vector database with zero infrastructure overhead
- 🤖 **Gemini-Powered** — uses Google's Gemini API for both embeddings and answer generation
- 📄 **Source Attribution** — every answer links back to its source file
- 🖼️ **Related Images** — surfaces relevant images extracted alongside document text
- ⚡ **FastAPI Backend** — clean REST API with a single `/rag/query` endpoint
- 🎨 **Streamlit Frontend** — interactive UI to ask questions and explore results
- 🧱 **PydanticAI Agent** — structured, type-safe agent framework powering the RAG pipeline

---

## 🏗️ Project Structure

```
ragbit/
│
├── backend/
│   ├── constants.py          # Shared constants (model names, paths, etc.)
│   ├── data_models.py        # Pydantic models for requests & responses
│   └── rag.py                # Core RAG pipeline (retrieval + generation)
│
├── frontend/
│   └── app.py                # Streamlit UI
│
├── data/                     # Drop your PDFs here
├── knowledge_base/           # LanceDB vector store (auto-generated)
│
├── ingestion.py              # Embeds text chunks and stores them in LanceDB
├── pdfs_to_text.py           # Extracts text (and images) from PDFs
├── api.py                    # FastAPI app — exposes /rag/query
├── .env                      # Environment variables (not committed)
└── README.md
```

---

## 🧠 How It Works

RAGbit follows a classic RAG pipeline, cleanly separated into offline ingestion and online querying:

```
┌─────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  PDF Files  │────▶│ pdfs_to_text.py  │────▶│  Raw Text/imgs  │
└─────────────┘     └──────────────────┘     └────────┬────────┘
                                                       │
                                               ┌───────▼────────┐
                                               │  ingestion.py  │
                                               │ (Gemini embeds)│
                                               └───────┬────────┘
                                                       │
                                               ┌───────▼────────┐
                                               │    LanceDB     │
                                               │  Vector Store  │
                                               └───────┬────────┘
                                                       │
              ┌──────────────┐             ┌───────────▼──────────┐
              │   User Query │────────────▶│  RAG Pipeline (rag.py)│
              └──────────────┘             │  Semantic Retrieval   │
                                           │  + Gemini LLM Answer  │
                                           └───────────┬──────────┘
                                                       │
                                           ┌───────────▼──────────┐
                                           │  FastAPI /rag/query  │
                                           └───────────┬──────────┘
                                                       │
                                           ┌───────────▼──────────┐
                                           │   Streamlit Frontend │
                                           └──────────────────────┘
```

**Step-by-step:**

1. **Extract** — `pdfs_to_text.py` parses PDFs in `/data` into raw text and images
2. **Embed** — `ingestion.py` sends text to Gemini's embedding model and stores vectors in LanceDB
3. **Query** — at runtime, the user's question is embedded and compared against stored vectors
4. **Retrieve** — the top-k most semantically similar chunks are fetched from LanceDB
5. **Generate** — retrieved context is passed to Gemini, which generates a grounded answer
6. **Respond** — FastAPI returns the answer, source path, and related images to the Streamlit UI

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- A [Google AI Studio](https://aistudio.google.com/) API key (free tier works)
- [`uv`](https://github.com/astral-sh/uv) *(recommended)* or `pip`

---

### 1. Clone the Repository

```bash
git clone https://github.com/uditjain/ragbit.git
cd ragbit
```

### 2. Install Dependencies

**Using `uv` (recommended — faster):**
```bash
uv venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
```

**Using `pip`:**
```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env   # or create manually
```

```env
# .env
GOOGLE_API_KEY=your_gemini_api_key_here
```

> Get your key at [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)

### 4. Add Your PDFs

Place your PDF files inside the `/data` directory:

```
data/
├── document1.pdf
├── report.pdf
└── handbook.pdf
```

### 5. Extract Text from PDFs

```bash
python pdfs_to_text.py
```

This parses all PDFs in `/data` and saves extracted text and images locally.

### 6. Ingest into Vector Database

```bash
python ingestion.py
```

This embeds all extracted text using Gemini and stores the vectors in LanceDB under `/knowledge_base`. This step only needs to be run once (or when you add new documents).

### 7. Start the FastAPI Backend

```bash
uvicorn api:app --reload --port 8000
```

API will be live at: `http://localhost:8000`
Interactive docs: `http://localhost:8000/docs`

### 8. Start the Streamlit Frontend

```bash
streamlit run frontend/app.py
```

UI will be live at: `http://localhost:8501`

> ⚠️ **The backend must be running before you launch the frontend.**

---

## 🎬 Demo

Once running, try asking questions like:

| Example Question | What It Tests |
|---|---|
| *"What are the key findings in the report?"* | Summarization |
| *"Explain the methodology used in chapter 3."* | Deep retrieval |
| *"What figures are referenced on page 12?"* | Image sourcing |
| *"Summarize the conclusions."* | Multi-chunk synthesis |

Each answer includes:
- ✅ The AI-generated response
- 📁 Source file path
- 🖼️ Related images (if any were extracted)

---

## 🔌 API Reference

### `POST /rag/query`

**Request:**
```json
{
  "query": "What is the main topic of the document?"
}
```

**Response:**
```json
{
  "answer": "The document primarily covers...",
  "source": "data/report.pdf",
  "images": ["knowledge_base/images/page_4_img_1.png"]
}
```

---

## ⚠️ Important Notes

- **Backend first** — always start `api.py` before `frontend/app.py`
- **`.env` is required** — the app will not start without a valid `GOOGLE_API_KEY`
- **LanceDB is automatic** — the `/knowledge_base` directory is created automatically on first ingestion; do not manually delete it between queries
- **Re-ingest on new docs** — adding new PDFs requires re-running `pdfs_to_text.py` and `ingestion.py`

---

## 🔭 Future Improvements

- [ ] **Text Chunking** — split documents into overlapping chunks for better retrieval precision *(high priority)*
- [ ] **Conversational UI** — multi-turn chat with memory across questions
- [ ] **Streaming Responses** — stream LLM output token-by-token to the frontend
- [ ] **Multi-file Upload** — drag-and-drop PDF upload directly from the UI
- [ ] **Re-ranking** — add a cross-encoder re-ranker to improve retrieval quality
- [ ] **Docker Support** — containerize the full stack for one-command deployment
- [ ] **Cloud Deployment** — deploy on Railway / Render / GCP with persistent storage

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| LLM & Embeddings | Google Gemini API |
| Agent Framework | PydanticAI |
| Vector Database | LanceDB |
| Backend | FastAPI + Uvicorn |
| Frontend | Streamlit |
| Language | Python 3.10+ |

---

## 👨‍💻 Author

**Udit Jain**

[![GitHub](https://img.shields.io/badge/GitHub-uditjain-181717?style=flat-square&logo=github)](https://github.com/uditjain)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin)](https://linkedin.com/in/uditjain)

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<div align="center">

**If RAGbit saved you time or gave you a head start — consider giving it a ⭐**

*It helps others discover the project and keeps the motivation going!*

</div>
