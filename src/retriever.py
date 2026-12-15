import re
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE_BASE_DIR = PROJECT_ROOT / "data" / "knowledge_base"


def load_policy_documents() -> list[dict]:
    """
    Load Markdown policy documents from the knowledge base.

    Each document retains its filename and full text.
    """

    documents = []

    if not KNOWLEDGE_BASE_DIR.exists():
        raise FileNotFoundError(
            f"Knowledge base directory does not exist: "
            f"{KNOWLEDGE_BASE_DIR}"
        )

    for file_path in sorted(KNOWLEDGE_BASE_DIR.glob("*.md")):
        content = file_path.read_text(encoding="utf-8").strip()

        if not content:
            raise ValueError(
                f"Policy document is empty: {file_path.name}"
            )

        documents.append({
            "filename": file_path.name,
            "content": content,
        })

    if not documents:
        raise FileNotFoundError(
            f"No Markdown policy documents found in "
            f"{KNOWLEDGE_BASE_DIR}"
        )

    return documents

POLICY_REFERENCE_PATTERN = re.compile(
    r"\b(?:SEC|RFD|DSP|SUB|ESC|CSP)-\d+(?:\.\d+)*\b"
)

MARKDOWN_HEADING_PATTERN = re.compile(
    r"^(#{1,6})\s+(.+?)\s*#*\s*$"
)


def extract_policy_reference(heading: str) -> str | None:
    """Extract a policy identifier from a heading."""

    match = POLICY_REFERENCE_PATTERN.search(heading)

    return match.group(0) if match else None


def parse_policy_sections(
    documents: list[dict],
) -> list[dict]:
    """
    Parse Markdown documents into heading-aware policy sections.

    Level-two headings establish parent sections.
    Level-three headings establish individual retrieval sections.
    Deeper headings, paragraphs, lists and tables remain intact
    within their containing section.
    """

    chunks = []

    for document in documents:
        filename = document["filename"]
        lines = document["content"].splitlines()

        document_title = ""
        parent_heading = None
        current_heading = None
        current_body = []

        def save_current_section():
            """Save the current section without changing its text."""

            nonlocal current_body

            if current_heading is None:
                return

            body = "\n".join(current_body).strip()

            if not body:
                return

            heading = current_heading["title"]
            level = current_heading["level"]

            parent_id = (
                parent_heading["reference"]
                if parent_heading
                else None
            )

            section_reference = current_heading["reference"]

            if section_reference:
                section_id = section_reference
            elif level == 3 and parent_id:
                section_id = f"{parent_id}::{heading}"
            else:
                section_id = f"SECTION::{heading}"

            contextual_heading = heading

            if level == 3 and parent_heading:
                contextual_heading = (
                    f"{parent_heading['title']}\n{heading}"
                )

            chunks.append({
                "chunk_id": f"{filename}::{section_id}",
                "source": filename,
                "document_title": document_title,
                "section_id": section_id,
                "section_title": heading,
                "parent_section": (
                    parent_heading["title"]
                    if parent_heading
                    else None
                ),
                "parent_section_id": parent_id,
                "content": f"{contextual_heading}\n\n{body}",
            })

        for line in lines:
            match = MARKDOWN_HEADING_PATTERN.match(line)

            if not match:
                current_body.append(line)
                continue

            level = len(match.group(1))
            heading = match.group(2).strip()

            if level == 1:
                save_current_section()

                document_title = heading
                parent_heading = None
                current_heading = None
                current_body = []

            elif level == 2:
                save_current_section()

                parent_heading = {
                    "title": heading,
                    "reference": extract_policy_reference(heading),
                }

                current_heading = {
                    "title": heading,
                    "reference": extract_policy_reference(heading),
                    "level": 2,
                }

                current_body = []

            elif level == 3:
                save_current_section()

                current_heading = {
                    "title": heading,
                    "reference": extract_policy_reference(heading),
                    "level": 3,
                }

                current_body = []

            else:
                # Preserve deeper headings inside their section.
                current_body.append(line)

        save_current_section()

    return chunks



def chunk_policy_sections(
    sections: list[dict],
    tokenizer,
    max_tokens: int = 220,
) -> list[dict]:
    """Split policy sections into embedding-safe chunks without breaking tables."""

    chunks = []

    def count_tokens(text: str) -> int:
        return len(
            tokenizer.encode(
                text,
                add_special_tokens=True,
                truncation=False,
            )
        )

    def split_table(block: str, prefix: str) -> list[str]:
        """Split a Markdown table by rows, repeating its header."""

        lines = [
            line.strip()
            for line in block.splitlines()
            if line.strip()
        ]

        if len(lines) < 3:
            raise ValueError("Markdown table is missing its header or rows.")

        header = lines[:2]
        data_rows = lines[2:]

        header_text = "\n".join(header)
        current_rows = []
        table_chunks = []

        if count_tokens(prefix + "\n\n" + header_text) > max_tokens:
            raise ValueError("Table header exceeds the chunk token limit.")

        for row in data_rows:
            candidate_rows = current_rows + [row]
            candidate_table = "\n".join(header + candidate_rows)
            candidate = prefix + "\n\n" + candidate_table

            if count_tokens(candidate) <= max_tokens:
                current_rows.append(row)
                continue

            if current_rows:
                table_chunks.append(
                    prefix + "\n\n" + "\n".join(header + current_rows)
                )

            single_row_table = prefix + "\n\n" + "\n".join(header + [row])

            if count_tokens(single_row_table) > max_tokens:
                raise ValueError(
                    f"An individual table row exceeds {max_tokens} tokens: {row}"
                )

            current_rows = [row]

        if current_rows:
            table_chunks.append(
                prefix + "\n\n" + "\n".join(header + current_rows)
            )

        return table_chunks

    def split_text_block(block: str, prefix: str) -> list[str]:
        """Split ordinary prose while keeping sentences together where possible."""

        sentences = re.split(r"(?<=[.!?])\s+", block.strip())

        pieces = []
        current = []

        for sentence in sentences:
            candidate = " ".join(current + [sentence])

            if count_tokens(prefix + "\n\n" + candidate) <= max_tokens:
                current.append(sentence)
                continue

            if current:
                pieces.append(" ".join(current))
                current = []

            if count_tokens(prefix + "\n\n" + sentence) <= max_tokens:
                current.append(sentence)
                continue

            words = sentence.split()
            word_group = []

            for word in words:
                candidate = " ".join(word_group + [word])

                if count_tokens(prefix + "\n\n" + candidate) <= max_tokens:
                    word_group.append(word)
                else:
                    if word_group:
                        pieces.append(" ".join(word_group))

                    word_group = [word]

            if word_group:
                current = word_group

        if current:
            pieces.append(" ".join(current))

        return pieces

    for section in sections:
        prefix = section["content"].split("\n\n", 1)[0]
        body = section["content"][len(prefix):].strip()

        if count_tokens(section["content"]) <= max_tokens:
            chunks.append({
                **section,
                "chunk_index": 0,
                "token_count": count_tokens(section["content"]),
            })
            continue

        blocks = [
            block.strip()
            for block in re.split(r"\n\s*\n", body)
            if block.strip() and block.strip() != "---"
        ]

        current_text = prefix
        section_chunks = []

        for block in blocks:
            candidate = current_text + "\n\n" + block

            if count_tokens(candidate) <= max_tokens:
                current_text = candidate
                continue

            if current_text != prefix:
                section_chunks.append(current_text)

            lines = [
                line.strip()
                for line in block.splitlines()
                if line.strip()
            ]

            is_table = (
                len(lines) >= 3
                and lines[0].startswith("|")
                and lines[1].startswith("|")
                and lines[1].count("---") >= 1
            )

            if is_table:
                table_pieces = split_table(block, prefix)
                section_chunks.extend(table_pieces)
                current_text = prefix

            elif count_tokens(prefix + "\n\n" + block) <= max_tokens:
                current_text = prefix + "\n\n" + block

            else:
                text_pieces = split_text_block(block, prefix)

                for piece in text_pieces[:-1]:
                    section_chunks.append(prefix + "\n\n" + piece)

                current_text = prefix + "\n\n" + text_pieces[-1]

        if current_text != prefix:
            section_chunks.append(current_text)

        for index, content in enumerate(section_chunks):
            chunks.append({
                **section,
                "chunk_id": f"{section['chunk_id']}::chunk-{index + 1}",
                "chunk_index": index,
                "content": content,
                "token_count": count_tokens(content),
            })

    return chunks