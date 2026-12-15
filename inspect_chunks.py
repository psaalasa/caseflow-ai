from sentence_transformers import SentenceTransformer

from src.retriever import (
    load_policy_documents,
    parse_policy_sections,
    chunk_policy_sections,
)

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

sections = parse_policy_sections(load_policy_documents())

chunks = chunk_policy_sections(
    sections,
    model.tokenizer,
    max_tokens=220,
)

print(f"Original sections: {len(sections)}")
print(f"Generated chunks: {len(chunks)}")
print(
    "Largest chunk:",
    max(chunk["token_count"] for chunk in chunks),
    "tokens",
)

print("\nCSP-09 chunks:")

for chunk in chunks:
    if chunk["section_id"] == "CSP-09":
        print(f"\n--- Chunk {chunk['chunk_index'] + 1} ---")
        print(chunk["content"])

print("\nSEC-02 chunks:")

for chunk in chunks:
    if chunk["section_id"] == "SEC-02":
        print(f"\n--- Chunk {chunk['chunk_index'] + 1} ---")
        print(chunk["content"])