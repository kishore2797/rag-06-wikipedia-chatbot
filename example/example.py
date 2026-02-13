#!/usr/bin/env python3
"""
RAG Tutorial 06 — Wikipedia Chatbot
Minimal example: fetch a Wikipedia summary, chunk, embed, store, and answer a query.
Run: pip install -r requirements.txt && python example.py
"""
import json
import urllib.parse
import urllib.request
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
WIKI_API = "https://en.wikipedia.org/api/rest_v1/page/summary/"


def fetch_wiki(topic: str) -> str:
    """Fetch Wikipedia summary for a topic."""
    url = WIKI_API + urllib.parse.quote(topic.replace(" ", "_"))
    with urllib.request.urlopen(url) as r:
        data = json.loads(r.read().decode())
    return (data.get("extract") or "") + " " + (data.get("description") or "")


def chunk(text: str, size: int = 200) -> list[str]:
    return [text[i : i + size].strip() for i in range(0, len(text), size) if text[i : i + size].strip()]


def main():
    topic = "RAG (retrieval-augmented generation)"
    print(f"Fetching Wikipedia: {topic}")
    text = fetch_wiki(topic)
    if not text.strip():
        print("No summary found. Try another topic.")
        return
    chunks = chunk(text)
    client = chromadb.Client(Settings(anonymized_telemetry=False))
    coll = client.get_or_create_collection("wiki_example")
    coll.add(
        ids=[f"c_{i}" for i in range(len(chunks))],
        embeddings=model.encode(chunks).tolist(),
        documents=chunks,
    )
    query = "What is retrieval-augmented generation used for?"
    results = coll.query(
        query_embeddings=model.encode([query]).tolist(),
        n_results=2,
        include=["documents"],
    )
    context = " ".join(results["documents"][0])
    print("Query:", query)
    print("Context (excerpt):", context[:200] + "...")
    print("\n→ In a full app you would pass context to an LLM for a cited answer.")


if __name__ == "__main__":
    main()
