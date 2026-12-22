
import chromadb
from sentence_transformers import SentenceTransformer

from src.vector_store import (
    CHROMA_DB_DIR,
    COLLECTION_NAME,
    EMBEDDING_MODEL_NAME,
)


# Load the embedding model once when this module is imported.
model = SentenceTransformer(EMBEDDING_MODEL_NAME)


def get_policy_collection():
    """Connect to the existing NexaPay policy collection."""

    client = chromadb.PersistentClient(
        path=str(CHROMA_DB_DIR)
    )

    return client.get_collection(
        name=COLLECTION_NAME
    )


def search_policy(query: str, n_results: int = 5) -> list[dict]:
    """Search NexaPay policies semantically and return unique sections."""

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty.")

    if (
        not isinstance(n_results, int)
        or isinstance(n_results, bool)
        or n_results < 1
    ):
        raise ValueError("n_results must be a positive integer.")

    collection = get_policy_collection()

    total_chunks = collection.count()

    if total_chunks == 0:
        return []

    query_embedding = model.encode(
        query,
        convert_to_numpy=True,
    )

    # Retrieve extra chunks to account for duplicate sections.
    candidate_count = min(n_results * 4, total_chunks)

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=candidate_count,
        include=[
            "documents",
            "metadatas",
            "distances",
        ],
    )

    matches = []
    seen_sections = set()

    for index in range(len(results["ids"][0])):
        metadata = results["metadatas"][0][index]
        section_id = metadata.get("section_id")

        if not section_id or section_id in seen_sections:
            continue

        seen_sections.add(section_id)

        matches.append({
            "chunk_id": results["ids"][0][index],
            "content": results["documents"][0][index],
            "metadata": metadata,
            "distance": results["distances"][0][index],
        })

        if len(matches) == n_results:
            break

    return matches


def get_policy_section(section_id: str) -> dict | None:
    """
    Retrieve an entire policy section using its exact metadata ID.

    Unlike semantic search, this does not depend on embedding similarity
    or result ranking. All chunks belonging to the requested section
    are retrieved and combined in their original order.
    """

    if not isinstance(section_id, str) or not section_id.strip():
        raise ValueError("section_id cannot be empty.")

    section_id = section_id.strip()

    collection = get_policy_collection()

    results = collection.get(
        where={"section_id": section_id},
        include=[
            "documents",
            "metadatas",
        ],
    )

    chunk_ids = results.get("ids") or []

    if not chunk_ids:
        return None

    documents = results.get("documents") or []
    metadatas = results.get("metadatas") or []

    chunks = []

    for index, chunk_id in enumerate(chunk_ids):
        metadata = metadatas[index] or {}
        content = documents[index]

        if not content:
            continue

        chunks.append({
            "chunk_id": chunk_id,
            "content": content,
            "metadata": metadata,
        })

    if not chunks:
        return None

    chunks.sort(
        key=lambda chunk: chunk["metadata"].get("chunk_index", 0)
    )

    first_metadata = chunks[0]["metadata"]

    return {
        "chunk_id": ",".join(
            chunk["chunk_id"] for chunk in chunks
        ),
        "chunk_ids": [
            chunk["chunk_id"] for chunk in chunks
        ],
        "content": "\n\n".join(
            chunk["content"] for chunk in chunks
        ),
        "metadata": first_metadata,
        "distance": None,
    }


if __name__ == "__main__":
    test_query = (
        "What four conditions must be met to classify two transactions "
        "as a confirmed Duplicate Charge under NexaPay policy?"
    )

    search_results = search_policy(test_query)

    print(f"\nSearch query: {test_query}")
    print(f"Results returned: {len(search_results)}")

    for index, result in enumerate(search_results, start=1):
        print(f"\n--- Result {index} ---")
        print(f"Section: {result['metadata']['section_id']}")
        print(f"Title: {result['metadata']['section_title']}")
        print(f"Distance: {result['distance']:.4f}")
        print(f"Content:\n{result['content']}")

    print("\nExact section lookup test:")

    exact_result = get_policy_section("SUB-04.5")

    if exact_result:
        print("Found:", exact_result["metadata"]["section_id"])
        print("Chunks:", len(exact_result["chunk_ids"]))
        print("Content:\n", exact_result["content"])
    else:
        print("SUB-04.5 was not found.")
