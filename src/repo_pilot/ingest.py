"""Local file ingestion and line-aware chunking."""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

DEFAULT_EXTENSIONS = {
    ".py",
    ".md",
    ".txt",
    ".json",
    ".yaml",
    ".yml",
    ".toml",
    ".ts",
    ".tsx",
    ".js",
    ".jsx",
    ".go",
    ".rs",
}

IGNORE_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".venv",
    "venv",
    "node_modules",
    "dist",
    "build",
    "target",
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
    ".repo_pilot_index",
}

TOKEN_PATTERN = re.compile(r"[A-Za-z0-9_]+|[\u4e00-\u9fff]")


@dataclass
class Chunk:
    """A line-aware document chunk."""

    path: str
    start_line: int
    end_line: int
    text: str
    terms: list[str]


@dataclass
class IndexStats:
    """Metadata for an index build."""

    root: str
    files_indexed: int
    chunks_indexed: int
    total_characters: int
    extensions: list[str]


def tokenize(text: str) -> list[str]:
    """Tokenize text for lightweight lexical retrieval."""

    return [match.group(0).lower() for match in TOKEN_PATTERN.finditer(text)]


def should_skip(path: Path) -> bool:
    """Return True if any directory component should be ignored."""

    return any(part in IGNORE_DIRS for part in path.parts)


def iter_files(root: Path, extensions: set[str], max_file_bytes: int) -> list[Path]:
    """Return indexable files under root."""

    files: list[Path] = []
    for file_path in root.rglob("*"):
        if not file_path.is_file():
            continue
        relative = file_path.relative_to(root)
        if should_skip(relative):
            continue
        if file_path.suffix.lower() not in extensions:
            continue
        try:
            if file_path.stat().st_size > max_file_bytes:
                continue
        except OSError:
            continue
        files.append(file_path)
    return sorted(files)


def chunk_text(
    text: str,
    relative_path: str,
    *,
    max_chars: int = 6000,
    overlap_lines: int = 4,
) -> list[Chunk]:
    """Chunk text while preserving line ranges."""

    lines = text.splitlines()
    if not lines:
        return []

    chunks: list[Chunk] = []
    start = 0
    while start < len(lines):
        current: list[str] = []
        char_count = 0
        end = start
        while end < len(lines):
            line = lines[end]
            next_count = char_count + len(line) + 1
            if current and next_count > max_chars:
                break
            current.append(line)
            char_count = next_count
            end += 1

        chunk_body = "\n".join(current).strip()
        if chunk_body:
            chunks.append(
                Chunk(
                    path=relative_path,
                    start_line=start + 1,
                    end_line=end,
                    text=chunk_body,
                    terms=tokenize(chunk_body),
                )
            )

        if end >= len(lines):
            break
        start = max(end - overlap_lines, start + 1)

    return chunks


def build_index(
    root: str | Path,
    output_dir: str | Path,
    *,
    extensions: set[str] | None = None,
    max_file_bytes: int = 512_000,
    max_chars: int = 6000,
) -> IndexStats:
    """Build an index from files under root and save it to output_dir/index.json."""

    root_path = Path(root).resolve()
    output_path = Path(output_dir).resolve()
    output_path.mkdir(parents=True, exist_ok=True)
    extensions = {ext.lower() for ext in (extensions or DEFAULT_EXTENSIONS)}

    chunks: list[Chunk] = []
    files_indexed = 0
    total_characters = 0
    seen_extensions: set[str] = set()

    for file_path in iter_files(root_path, extensions, max_file_bytes):
        relative_path = str(file_path.relative_to(root_path))
        try:
            text = file_path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        file_chunks = chunk_text(text, relative_path, max_chars=max_chars)
        if not file_chunks:
            continue
        chunks.extend(file_chunks)
        files_indexed += 1
        total_characters += len(text)
        seen_extensions.add(file_path.suffix.lower())

    stats = IndexStats(
        root=str(root_path),
        files_indexed=files_indexed,
        chunks_indexed=len(chunks),
        total_characters=total_characters,
        extensions=sorted(seen_extensions),
    )

    index_payload = {
        "version": 1,
        "stats": asdict(stats),
        "chunks": [asdict(chunk) for chunk in chunks],
    }
    (output_path / "index.json").write_text(
        json.dumps(index_payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return stats
