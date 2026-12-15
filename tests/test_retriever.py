from sentence_transformers import SentenceTransformer

from src.retriever import chunk_policy_sections
from src.retriever import (
    load_policy_documents,
    parse_policy_sections,
)


def get_policy_sections():
    documents = load_policy_documents()
    return parse_policy_sections(documents)


def test_load_policy_documents():
    documents = load_policy_documents()

    assert len(documents) == 6

    filenames = {
        document["filename"] for document in documents
    }

    assert filenames == {
        "account_security_policy.md",
        "customer_escalation_guidelines.md",
        "customer_support_procedures.md",
        "payment_dispute_procedures.md",
        "refund_policy.md",
        "subscription_billing_policy.md",
    }


def test_policy_documents_have_content():
    documents = load_policy_documents()

    for document in documents:
        assert document["content"].strip()


def test_policy_sections_are_created():
    sections = get_policy_sections()

    assert len(sections) > 50


def test_policy_references_are_preserved():
    sections = get_policy_sections()

    section_ids = {
        section["section_id"] for section in sections
    }

    assert "RFD-04.1" in section_ids
    assert "RFD-04.2" in section_ids
    assert "SEC-04.2" in section_ids
    assert "DSP-03.2" in section_ids


def test_parent_sections_are_preserved():
    sections = get_policy_sections()

    refund_section = next(
        section for section in sections
        if section["section_id"] == "RFD-04.2"
    )

    assert refund_section["parent_section_id"] == "RFD-04"
    assert "Duplicate and Incorrect Charges" in (
        refund_section["parent_section"]
    )


def test_section_metadata_is_complete():
    sections = get_policy_sections()

    for section in sections:
        assert section["chunk_id"]
        assert section["source"]
        assert section["section_id"]
        assert section["section_title"]
        assert section["content"].strip()


def test_chunk_ids_are_unique():
    sections = get_policy_sections()

    chunk_ids = [
        section["chunk_id"] for section in sections
    ]

    assert len(chunk_ids) == len(set(chunk_ids))


def test_csp_workflow_steps_keep_parent_context():
    sections = get_policy_sections()

    step_section = next(
        section for section in sections
        if section["section_title"].startswith("Step 1:")
    )

    assert step_section["parent_section_id"] == "CSP-04"
    assert "Step 1:" in step_section["content"]

def test_chunks_stay_within_token_limit():
    model = SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    sections = get_policy_sections()

    chunks = chunk_policy_sections(
        sections,
        model.tokenizer,
        max_tokens=220,
    )

    for chunk in chunks:
        assert chunk["token_count"] <= 220


def test_chunk_ids_are_unique_after_splitting():
    model = SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    chunks = chunk_policy_sections(
        get_policy_sections(),
        model.tokenizer,
    )

    chunk_ids = [chunk["chunk_id"] for chunk in chunks]

    assert len(chunk_ids) == len(set(chunk_ids))


def test_chunk_metadata_is_preserved():
    model = SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    chunks = chunk_policy_sections(
        get_policy_sections(),
        model.tokenizer,
    )

    for chunk in chunks:
        assert chunk["source"]
        assert chunk["section_id"]
        assert chunk["section_title"]
        assert chunk["parent_section_id"] is not None or (
            chunk["parent_section"] is None
        )


def test_oversized_sections_produce_multiple_chunks():
    model = SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    chunks = chunk_policy_sections(
        get_policy_sections(),
        model.tokenizer,
    )

    csp_chunks = [
        chunk for chunk in chunks
        if chunk["section_id"] == "CSP-09"
    ]

    assert len(csp_chunks) > 1

    
def test_markdown_table_rows_are_preserved_after_chunking():
    import re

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

    for section in sections:
        blocks = re.split(r"\n\s*\n", section["content"])

        for block in blocks:
            lines = [
                line.strip()
                for line in block.splitlines()
                if line.strip()
            ]

            is_table = (
                len(lines) >= 3
                and lines[0].startswith("|")
                and lines[1].startswith("|")
                and "---" in lines[1]
            )

            if not is_table:
                continue

            matching_chunks = [
                chunk
                for chunk in chunks
                if chunk["source"] == section["source"]
                and chunk["section_id"] == section["section_id"]
            ]

            combined_content = "\n".join(
                chunk["content"] for chunk in matching_chunks
            )

            # Every original data row must survive intact.
            for row in lines[2:]:
                assert row in combined_content, (
                    f"Table row was lost or altered in "
                    f"{section['section_id']}: {row}"
                )

            # Every chunk containing table data must repeat
            # the original table header and separator.
            for chunk in matching_chunks:
                if any(
                    row in chunk["content"]
                    for row in lines[2:]
                ):
                    assert lines[0] in chunk["content"]
                    assert lines[1] in chunk["content"]


def test_prose_content_is_preserved_after_chunking():
    import re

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

    def normalise(text):
        return " ".join(text.split())

    for section in sections:
        prefix = section["content"].split("\n\n", 1)[0]
        body = section["content"][len(prefix):].strip()

        section_chunks = [
            chunk
            for chunk in chunks
            if chunk["source"] == section["source"]
            and chunk["section_id"] == section["section_id"]
        ]

        # Remove the repeated heading from each chunk so that
        # the original section content can be checked in order.
        reconstructed_body = []

        for chunk in section_chunks:
            content = chunk["content"]

            if content.startswith(prefix):
                content = content[len(prefix):].strip()

            reconstructed_body.append(content)

        combined_content = normalise(
            "\n".join(reconstructed_body)
        )

        original_blocks = re.split(r"\n\s*\n", body)

        for block in original_blocks:
            block = block.strip()

            if not block or block == "---":
                continue

            lines = [
                line.strip()
                for line in block.splitlines()
                if line.strip()
            ]

            # Table rows are covered by the separate table test.
            is_table = (
                len(lines) >= 3
                and lines[0].startswith("|")
                and lines[1].startswith("|")
                and "---" in lines[1]
            )

            if is_table:
                continue

            original_text = normalise(block)

            assert original_text in combined_content, (
                f"Policy text was lost or altered in "
                f"{section['section_id']}: {block}"
            )
