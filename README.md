# Enterprise Document Intelligence

A RAG-based document question answering system built using:

- FastAPI
- Streamlit
- LangChain
- ChromaDB
- Ollama (Llama 3)
- HuggingFace Embeddings

## Features

- PDF ingestion
- Vector search with ChromaDB
- Retrieval-Augmented Generation (RAG)
- FastAPI backend
- Streamlit frontend

## Setup

### Clone

```bash
git clone <repo-url>
cd Enterprise-Document-Intelligence
```

### Create Environment

```bash
python -m venv venv
source venv/bin/activate
```

### Install

```bash
pip install -r requirements.txt
```

### Run API

```bash
uvicorn app.api:app --reload
```

### Run UI

```bash
streamlit run ui/streamlit_app.py
```