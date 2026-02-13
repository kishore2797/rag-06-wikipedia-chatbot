# 🤖 RAG Tutorial 06 — Wikipedia Chatbot

<p align="center">
  <a href="https://github.com/kishore2797/mastering-rag"><img src="https://img.shields.io/badge/Series-Mastering_RAG-blue?style=for-the-badge" /></a>
  <img src="https://img.shields.io/badge/Part-6_of_16-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Difficulty-Intermediate-yellow?style=for-the-badge" />
</p>

> **Part of the [Mastering RAG](https://github.com/kishore2797/mastering-rag) tutorial series**  
> Previous: [05 — Basic RAG Pipeline](https://github.com/kishore2797/rag-05-basic-rag-pipeline) | Next: [07 — Parent-Document Retrieval](https://github.com/kishore2797/rag-07-parent-document-retrieval)

---

## 🌍 Real-World Scenario

> A teacher wants a classroom assistant that students can ask about any topic they're studying. Unlike ChatGPT, it should **cite Wikipedia sources** so students can verify facts. The teacher adds "Photosynthesis," "World War II," and "Python programming" as topics. Students ask questions, and the bot answers from those specific Wikipedia articles — no hallucinated facts, every claim traceable to a source URL.

---

## 🏗️ What You'll Build

A chatbot that fetches Wikipedia articles on any topic, builds a searchable vector knowledge base, and answers factual questions with source citations. Unlike static file RAG, this system works with **live, evolving data**.

```
"Add topic: Quantum Computing" ──→ Fetch Wikipedia articles ──→ Chunk & embed ──→ Store
                                                                                    ↓
"How do quantum gates work?" ──→ Retrieve from knowledge base ──→ Answer + citations
```

## 🔑 Key Concepts

- **Dynamic data ingestion**: fetch and index data from live APIs (not just static files)
- **Knowledge base management**: add topics, remove them, track what's indexed
- **Multi-topic retrieval**: search across multiple Wikipedia articles simultaneously
- **Citation generation**: every answer links back to the Wikipedia source

## 🛠 Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.11+ · FastAPI · Wikipedia API · ChromaDB · Sentence-Transformers · OpenAI |
| Frontend | React 19 · Vite · Tailwind CSS · Lucide Icons |

## 🚀 Quick Start

### Backend

```bash
cd backend
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Add your OpenAI API key
uvicorn web_app:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173 — add topics, build your knowledge base, and chat.

## 📦 Example

A minimal runnable example is in the `example/` folder:

```bash
cd example
pip install -r requirements.txt
python example.py
```

It fetches a Wikipedia summary, chunks and embeds it, and runs a query (LLM step is noted for the full app).

## 📖 What You'll Learn

1. How to build RAG over live, dynamic data sources
2. Knowledge base lifecycle: add, update, remove topics
3. Multi-document retrieval and context assembly
4. Building a conversational chat interface for RAG
5. When dynamic RAG is better than static file RAG

## 📋 Prerequisites

- Python 3.11+ and Node.js 18+
- Concepts from [Tutorial 05](https://github.com/kishore2797/rag-05-basic-rag-pipeline) (basic RAG pipeline)
- OpenAI API key (for answer generation)

## ✏️ Exercises

1. **Topic depth**: Add 3 closely related topics (e.g., "Machine Learning," "Deep Learning," "Neural Networks"). Ask a question that spans all three — does the bot synthesize across articles?
2. **Freshness test**: Add a topic about a recent event. Does Wikipedia have it? How would you handle topics Wikipedia hasn't covered yet?
3. **Disambiguation**: Search for "Python" — you'll get the programming language AND the snake. How does the system handle ambiguous topics?
4. **Scale experiment**: Add 20+ topics. Does retrieval quality degrade? At what point do unrelated topics start appearing in results?
5. **Custom data source**: Replace the Wikipedia fetcher with a news API (e.g., NewsAPI) or a documentation site. What changes?

## ⚠️ Common Mistakes

| Mistake | Why It Happens | How to Fix |
|---------|---------------|------------|
| Wikipedia API returns no results | Topic name doesn't match Wikipedia's title exactly | Use Wikipedia's search endpoint to find the closest matching article |
| Stale knowledge base after topic removal | Chunks from deleted topics still in vector store | Delete vectors by metadata filter (source=topic_name) when removing topics |
| Answers cite "Wikipedia" but no specific article | Citation prompt is too vague | Include the article title and section in chunk metadata, and instruct the LLM to cite them |
| Rate limiting from Wikipedia API | Too many requests in a short time | Add request throttling and cache fetched articles locally |

## 📚 Further Reading

- [Wikipedia API Documentation](https://www.mediawiki.org/wiki/API:Main_page) — Official MediaWiki API
- [Building RAG Over APIs](https://blog.langchain.dev/building-rag-over-apis/) — Patterns for non-file data sources
- [Dynamic Document Indexing](https://docs.trychroma.com/docs/collections/modify-data) — ChromaDB's add/update/delete patterns

## ➡️ Next Steps

Ready for more advanced retrieval? Head to **[Tutorial 07 — Parent-Document Retrieval](https://github.com/kishore2797/rag-07-parent-document-retrieval)** to learn how splitting retrieval chunks from context chunks improves answer quality.

---

<p align="center">
  <sub>Part of <a href="https://github.com/kishore2797/mastering-rag">Mastering RAG — From Zero to Production</a></sub>
</p>
