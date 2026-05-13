# Vectorless RAG

A clean reasoning-based Vectorless RAG system built using FastAPI and Gemini.

---

# Features

- PDF Upload
- Text Extraction using PyMuPDF
- Hierarchical Node-Based Retrieval
- Gemini-Powered Reasoning
- Vectorless Retrieval
- Reasoning Trail Generation
- JSON Index Storage
- Modern React UI

---

# Tech Stack

## Backend
- FastAPI
- Gemini 3 Flash Preview
- PyMuPDF
- Pydantic

## Frontend
- React
- Tailwind CSS

---

# Project Structure

```bash
VectorlessRag/
│
├── api/
├── core/
├── ingestion/
├── llm/
├── models/
├── retrieval/
├── services/
├── storage/
│
├── main.py
├── requirements.txt
└── .env
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/nyasalohiya/Vectorless_Rag.git
```

---

## Create Virtual Environment

```bash
python -m venv .venv
```

---

## Activate Environment

### Windows

```bash
.venv\\Scripts\\activate
```

### Linux/Mac

```bash
source .venv/bin/activate
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create `.env`

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

---

# Run Backend

```bash
uvicorn VectorlessRag.main:app --reload
```

---

# API Endpoints

## Upload PDF

```http
POST /upload
```

---

## Query Document

```http
POST /query
```

Body:

```json
{
  "question": "What is Quality Manual?"
}
```

---

# How Vectorless RAG Works

Traditional RAG uses:
- embeddings
- vector databases
- cosine similarity

This project instead uses:
- hierarchical nodes
- reasoning-based retrieval
- Gemini semantic understanding

Flow:

```text
PDF
 ↓
Text Extraction
 ↓
Node Creation
 ↓
Reasoning-Based Retrieval
 ↓
Answer Generation
```

---

# Future Improvements

- Section-Based Hierarchy
- BM25 Hybrid Retrieval
- Graph RAG
- Multi-Hop Reasoning
- Vision RAG
- LangGraph Integration
- MCP Integration

---

# Author

Nyasa Lohiya
