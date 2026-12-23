from pathlib import Path

SUPPORTED_EXTENSIONS = {".txt"}


def load_document(path: str | Path) -> str:
    path = Path(path)

    if not path.is_file():
        raise FileNotFoundError(path)

    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Unsupported file format: {path.suffix}")

    return path.read_text(encoding="utf-8", errors="replace")


def load_documents(directory: str | Path) -> dict[str, str]:
    directory = Path(directory)

    if not directory.is_dir():
        raise NotADirectoryError(directory)

    documents = {}

    for path in sorted(directory.rglob("*")):
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
            documents[str(path)] = load_document(path)

    return documents
