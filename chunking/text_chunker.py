import re
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Chunk:
    text: str
    document_id: str
    source_name: str
    chunk_id: int


class TextChunker:
    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
    ):
        if chunk_size <= 0:
            raise ValueError("chunk_size must be positive")

        if chunk_overlap < 0 or chunk_overlap >= chunk_size:
            raise ValueError("chunk_overlap must be >= 0 and < chunk_size")

        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def split(self, text: str) -> list[str]:
        if not text.strip():
            return []

        chunks = []
        start = 0
        text_length = len(text)

        while start < text_length:
            hard_end = min(start + self.chunk_size, text_length)
            end = hard_end

            if hard_end < text_length:
                min_boundary = start + int(self.chunk_size * 0.7)

                boundaries = [
                    match.end()
                    for match in re.finditer(
                        r"\n\n+|(?<=[.!?])\s+",
                        text[start + 1 : hard_end],
                    )
                ]

                boundaries = [start + 1 + boundary for boundary in boundaries if start + 1 + boundary >= min_boundary]

                if boundaries:
                    end = boundaries[-1]

            chunk = text[start:end].strip()

            if chunk:
                chunks.append(chunk)

            if end >= text_length:
                break

            next_start = end - self.chunk_overlap

            while end > next_start > 0 and not text[next_start].isspace():
                next_start -= 1

            start = max(next_start, start + 1)

        return chunks

    def create_chunks(
        self,
        text: str,
        source_name: str,
        document_id: str | None = None,
    ) -> list[Chunk]:
        if document_id is None:
            document_id = Path(source_name).stem

        texts = self.split(text)

        return [
            Chunk(
                text=chunk_text,
                document_id=document_id,
                source_name=source_name,
                chunk_id=index,
            )
            for index, chunk_text in enumerate(texts)
        ]
