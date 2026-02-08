# PDF Ingestion & LLM Q&A System

A Retrieval-Augmented Generation (RAG) application that ingests PDF documents, creates vector embeddings, and provides an interactive chat interface for semantic Q&A.

## Overview

This project demonstrates a complete pipeline for document-based question answering using modern AI/ML techniques. It processes PDF files, stores their content as vector embeddings in PostgreSQL with PGVector, and uses OpenAI's LLM to answer questions based on the document content.

## Architecture

```
┌─────────────┐     ┌──────────────┐     ┌─────────────────┐
│   PDF File  │────▶│   Chunking   │────▶│   Embeddings    │
└─────────────┘     │  (1000 char) │     │ (OpenAI API)    │
                    └──────────────┘     └────────┬────────┘
                                                  │
                                                  ▼
┌─────────────┐     ┌──────────────┐     ┌─────────────────┐
│  LLM Answer │◀────│   Context    │◀────│    PGVector     │
│  (GPT-4)    │     │  Retrieval   │     │   (PostgreSQL)  │
└─────────────┘     └──────────────┘     └─────────────────┘
```

## Key Concepts

### RAG (Retrieval-Augmented Generation)
Combines document retrieval with LLM generation to provide accurate, context-aware responses grounded in the source document.

### Vector Embeddings
Converts text chunks into high-dimensional vectors using OpenAI's `text-embedding-3-small` model, enabling semantic similarity search.

### Semantic Search
Uses cosine similarity on vector embeddings to find the most relevant document sections for a given query.

### Text Chunking
Implements recursive character text splitting (1000 characters with 150 character overlap) for optimal context preservation.

## Tech Stack

| Category | Technology |
|----------|------------|
| **Language** | Python 3.x |
| **LLM Framework** | LangChain |
| **Embeddings** | OpenAI text-embedding-3-small |
| **Chat Model** | GPT-4 |
| **Vector Database** | PostgreSQL + PGVector |
| **PDF Processing** | PyPDF |
| **Infrastructure** | Docker Compose |

## Project Structure

```
├── src/
│   ├── ingest.py            # PDF processing & embedding pipeline
│   ├── search.py            # Vector similarity search
│   ├── chat.py              # Interactive Q&A interface
│   └── generate_sample_pdf.py  # Sample PDF generator
├── docker-compose.yml
├── requirements.txt
└── .env.example
```

## Modules

### `ingest.py`
Handles the complete ingestion pipeline:
- Loads PDF documents using PyPDFLoader
- Splits content into manageable chunks
- Generates vector embeddings via OpenAI API
- Stores embeddings in PGVector collection
- Monitors system resources (CPU, memory, disk) during processing

### `search.py`
Performs semantic similarity search:
- Connects to the PGVector index
- Retrieves top-k relevant document chunks
- Returns contextually similar content for queries

### `chat.py`
Interactive REPL interface:
- Accepts user questions
- Retrieves relevant context via semantic search
- Sends context + query to LLM
- Returns AI-generated answers grounded in document content

## Getting Started

### Prerequisites
- Python 3.8+
- Docker & Docker Compose
- OpenAI API Key

### Installation

1. Clone the repository
```bash
git clone https://github.com/yourusername/pdf-llm-qa.git
cd pdf-llm-qa
```

2. Start PostgreSQL with PGVector
```bash
docker-compose up -d
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Configure environment variables
```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

### Usage

1. **Ingest a PDF document**
```bash
python src/ingest.py
```

2. **Start the interactive chat**
```bash
python src/chat.py
```

3. **Ask questions about your document**
```
> What are REITs and how do they work?
> What are the different types of REITs?
> What are the benefits of investing in REITs?
> exit
```

## Dependencies

```
langchain-text-splitters
langchain-openai
langchain-community
langchain-postgres
pypdf
python-dotenv
psutil
fpdf2
```

## License

This project is open source and available under the [MIT License](LICENSE).

---

Built with LangChain, OpenAI, and PGVector
