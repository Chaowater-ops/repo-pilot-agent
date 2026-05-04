"""Local BM25-style retrieval over an index produced by ingest.py."""

from __future__ import annotations

import json
import math
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from repo_pilot.ingest import Chunk, tokenize


@dataclass
class RetrievedChunk:
    """A chunk returned by the retriever."""

    chunk: Chunk
    score: float


class LocalIndex:
    """In-memory local index for lightweight retrieval."""

    def __init__(self, chunks: list[Chunk], stats: dict):
        self.chunks = chunks
        self.stats = stats
        self.term_frequencies = [Counter(chunk.terms) for chunk in chunks]
        self.doc_freq: Counter[str] = Counter()
        for terms in self.term_frequencies:
            self.doc_freq.update(terms.keys())
        self.avg_doc_len = (
            sum(len(chunk.terms) for chunk in chunks) / len(chunks) if chunks else 1.0
        )

    @classmethod
    def load(cls, index_dir: str | Path) -> "LocalIndex":
        """Load an index from disk."""

        path = Path(index_dir) / "index.json"
        payload = json.loads(path.read_text(encoding="utf-8"))
        chunks = [Chunk(**item) for item in payload.get("chunks", [])]
        return cls(chunks=chunks, stats=payload.get("stats", {}))

    def retrieve(self, query: str, *, top_k: int = 6) -> list[RetrievedChunk]:
        """Return top-k chunks for a query."""

        if not self.chunks:
            return []
        query_terms = tokenize(query)
        if not query_terms:
            return []
        query_counter = Counter(query_terms)
        scores: list[RetrievedChunk] = []
        n_docs = len(self.chunks)
        k1 = 1.5
        b = 0.75

        for chunk, tf in zip(self.chunks, self.term_frequencies, strict=True):
            score = 0.0
            doc_len = max(len(chunk.terms), 1)
            for term, query_weight in query_counter.items():
                if term not in tf:
                    continue
                df = self.doc_freq.get(term, 0)
                idf = math.log(1 + (n_docs - df + 0.5) / (df + 0.5))
                freq = tf[term]
                denom = freq + k1 * (1 - b + b * doc_len / self.avg_doc_len)
                score += query_weight * idf * (freq * (k1 + 1)) / denom
            if score > 0:
                scores.append(RetrievedChunk(chunk=chunk, score=score))

        return sorted(scores, key=lambda item: item.score, reverse=True)[:top_k]


def format_context(results: list[RetrievedChunk], *, max_chars: int = 24000) -> str:
    """Format retrieved chunks into a compact context block."""

    blocks: list[str] = []
    used = 0
    for result in results:
        chunk = result.chunk
        header = f"[source: {chunk.path}:{chunk.start_line}-{chunk.end_line}, score={result.score:.2f}]"
        block = f"{header}\n{chunk.text}"
        if used + len(block) > max_chars:
            break
        blocks.append(block)
        used += len(block)
    return "\n\n---\n\n".join(blocks)
