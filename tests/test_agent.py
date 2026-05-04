from pathlib import Path

from repo_pilot.agent import answer_question, build_messages
from repo_pilot.ingest import build_index
from repo_pilot.retrieve import LocalIndex


def test_build_messages_contains_context_and_question():
    messages = build_messages("What is this?", "source context")
    assert messages[0]["role"] == "system"
    assert "source context" in messages[1]["content"]
    assert "What is this?" in messages[1]["content"]


def test_mock_answer_works(tmp_path: Path):
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "spec.md").write_text(
        "The project uses a provider adapter for long-context coding agents.",
        encoding="utf-8",
    )
    out = tmp_path / "idx"
    build_index(docs, out)
    index = LocalIndex.load(out)

    result = answer_question(index, "long-context coding agents", mock=True)
    assert "Mock RepoPilot answer" in result.answer
    assert result.retrieved
