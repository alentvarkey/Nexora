from pathlib import Path
from uuid import uuid4

import chromadb
from pypdf import PdfReader

from ai.embeddings import embed_query, embed_texts
from ai.gemini_service import ask_gemini


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = PROJECT_ROOT / "docs"
CHROMA_DIR = PROJECT_ROOT / "chroma_db"
COLLECTION_NAME = "placement_knowledge"


def ingest_documents(docs_dir: str | Path = DOCS_DIR) -> dict:
    docs_path = Path(docs_dir)

    if not docs_path.exists():
        return {
            "status": "error",
            "message": f"Docs folder not found: {docs_path}",
            "documents": 0,
            "chunks": 0,
        }

    pdf_files = sorted(docs_path.glob("*.pdf"))

    if not pdf_files:
        return {
            "status": "error",
            "message": f"No PDF files found in: {docs_path}",
            "documents": 0,
            "chunks": 0,
        }

    collection = _get_collection()
    chunks = []
    metadatas = []
    ids = []

    for pdf_file in pdf_files:
        text = _extract_pdf_text(pdf_file)
        file_chunks = _chunk_text(text)

        for index, chunk in enumerate(file_chunks):
            chunks.append(chunk)
            metadatas.append(
                {
                    "source": pdf_file.name,
                    "chunk_index": index,
                }
            )
            ids.append(f"{pdf_file.stem}-{index}-{uuid4().hex[:8]}")

    if not chunks:
        return {
            "status": "error",
            "message": "PDF files were found, but no readable text could be extracted.",
            "documents": len(pdf_files),
            "chunks": 0,
        }

    embeddings = embed_texts(chunks)
    collection.add(
        ids=ids,
        documents=chunks,
        metadatas=metadatas,
        embeddings=embeddings,
    )

    return {
        "status": "success",
        "message": "Documents ingested successfully.",
        "documents": len(pdf_files),
        "chunks": len(chunks),
    }


def ask_rag_question(question: str, top_k: int = 4) -> dict:
    if not question.strip():
        return {
            "answer": "Ask a placement-related question first.",
            "sources": [],
            "context": [],
        }

    collection = _get_collection()

    if collection.count() == 0:
        return {
            "answer": "No knowledge base documents have been ingested yet.",
            "sources": [],
            "context": [],
        }

    query_embedding = embed_query(question)
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
    )

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    sources = _format_sources(metadatas)
    context = "\n\n".join(documents)

    prompt = f"""
You are a placement preparation chatbot.

Answer the student's question using the provided knowledge base context.

Rules:
- Prefer the context over general knowledge.
- If the context does not contain enough information, say what is missing and then give brief general guidance.
- Keep the answer clear and student-friendly.
- Do not mention ChromaDB, embeddings, or internal retrieval.

Context:
{context}

Question:
{question}
"""

    answer = ask_gemini(prompt)

    return {
        "answer": answer,
        "sources": sources,
        "context": documents,
    }


def reset_knowledge_base() -> dict:
    client = _get_client()
    existing = [collection.name for collection in client.list_collections()]

    if COLLECTION_NAME in existing:
        client.delete_collection(COLLECTION_NAME)

    _get_collection()

    return {
        "status": "success",
        "message": "Knowledge base reset successfully.",
    }


def _get_client():
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)
    return chromadb.PersistentClient(path=str(CHROMA_DIR))


def _get_collection():
    client = _get_client()
    return client.get_or_create_collection(name=COLLECTION_NAME)


def _extract_pdf_text(pdf_path: Path) -> str:
    reader = PdfReader(str(pdf_path))
    pages = []

    for page in reader.pages:
        text = page.extract_text()
        if text:
            pages.append(text.strip())

    return "\n\n".join(pages)


def _chunk_text(text: str, chunk_size: int = 900, overlap: int = 150) -> list[str]:
    words = text.split()

    if not words:
        return []

    chunks = []
    start = 0

    while start < len(words):
        end = start + chunk_size
        chunks.append(" ".join(words[start:end]))
        start = end - overlap

    return chunks


def _format_sources(metadatas: list[dict]) -> list[str]:
    sources = []

    for metadata in metadatas:
        source = metadata.get("source", "unknown")
        chunk_index = metadata.get("chunk_index", 0)
        label = f"{source}#chunk-{chunk_index}"

        if label not in sources:
            sources.append(label)

    return sources
