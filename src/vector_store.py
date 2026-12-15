
import chromadb
from sentence_transformers import SentenceTransformer

from src.retriever import (
    load_policy_documents,
    parse_policy_sections,
    chunk_policy_sections,
)


# The embedding model converts text into numerical vectors.
EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# ChromaDB will store the policy chunks and their embeddings here.
PROJECT_ROOT = __import__("pathlib").Path(__file__).resolve().parent.parent
CHROMA_DB_DIR = PROJECT_ROOT / "chroma_db"

COLLECTION_NAME = "nexapay_policies"


def create_vector_store():
    """Build and persist the NexaPay policy vector database."""

    print("Loading embedding model...")

    model = SentenceTransformer(EMBEDDING_MODEL_NAME)

    print("Loading policy documents...")

    documents = load_policy_documents()
    sections = parse_policy_sections(documents)

    print(f"Parsed {len(sections)} policy sections.")

    print("Chunking policy sections...")

    chunks = chunk_policy_sections(
        sections,
        model.tokenizer,
        max_tokens=220,
    )

    print(f"Created {len(chunks)} chunks.")

    print("Generating embeddings...")

    texts = [chunk["content"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        show_progress_bar=True,
        convert_to_numpy=True,
    )

    print("Connecting to ChromaDB...")

    client = chromadb.PersistentClient(
        path=str(CHROMA_DB_DIR)
    )

    # Rebuild the collection each time this function runs.
    # This prevents duplicate records when rebuilding the database.
    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass

    collection = client.create_collection(
        name=COLLECTION_NAME,
        metadata={"description": "NexaPay internal policy knowledge base"},
    )

    print("Storing policy chunks...")

    collection.add(
        ids=[chunk["chunk_id"] for chunk in chunks],
        documents=texts,
        embeddings=embeddings.tolist(),
        metadatas=[
            {
                "source": chunk["source"],
                "section_id": chunk["section_id"] or "",
                "section_title": chunk["section_title"],
                "parent_section": chunk["parent_section"] or "",
                "parent_section_id": chunk["parent_section_id"] or "",
                "chunk_index": chunk["chunk_index"],
                "token_count": chunk["token_count"],
            }
            for chunk in chunks
        ],
    )

    print("\nVector store successfully created.")
    print(f"Stored chunks: {collection.count()}")
    print(f"Database location: {CHROMA_DB_DIR}")

    return collection


if __name__ == "__main__":
    create_vector_store()
