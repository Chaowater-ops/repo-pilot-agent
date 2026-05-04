from pathlib import Path

from repo_pilot.ingest import build_index, chunk_text, tokenize
from repo_pilot.retrieve import LocalIndex


def test_tokenize_handles_code_words_and_cjk():
    assert "mimo" in tokenize("MiMo agent 测试")
    assert "测" in tokenize("MiMo agent 测试")


def test_chunk_text_creates_line_ranges():
    chunks = chunk_text("a\nb\nc", "demo.md", max_chars=4, overlap_lines=0)
    assert chunks
    assert chunks[0].path == "demo.md"
    assert chunks[0].start_line == 1


def test_build_index_roundtrip(tmp_path: Path):
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "note.md").write_text("long context repository agent", encoding="utf-8")
    out = tmp_path / "index"

    stats = build_index(docs, out)
    assert stats.files_indexed == 1
    assert stats.chunks_indexed == 1

    index = LocalIndex.load(out)
    results = index.retrieve("long context")
    assert results
    assert results[0].chunk.path == "note.md"
