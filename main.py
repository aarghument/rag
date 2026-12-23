from dataclasses import asdict

from chunking.text_chunker import TextChunker
from loader.file_loader import load_documents
from loader.text_cleaner import clean_text


chunker = TextChunker(
    chunk_size=1000,
    chunk_overlap=150,
)

documents = load_documents("knowledge_base")

all_chunks = []

for path, content in documents.items():
    cleaned_text = clean_text(content)

    chunks = chunker.create_chunks(
        text=cleaned_text,
        source_name=path,
    )

    all_chunks.extend(chunks)

for chunk in all_chunks:
    print(asdict(chunk))