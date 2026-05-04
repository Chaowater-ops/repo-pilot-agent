"""Command-line interface for RepoPilot."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from repo_pilot.agent import answer_question
from repo_pilot.config import ProviderConfig, load_config
from repo_pilot.ingest import DEFAULT_EXTENSIONS, build_index
from repo_pilot.providers.base import ProviderError
from repo_pilot.providers.mimo import MimoProvider
from repo_pilot.report import write_project_report
from repo_pilot.retrieve import LocalIndex


def parse_extensions(raw: str | None) -> set[str]:
    """Parse comma-separated file extensions."""

    if not raw:
        return DEFAULT_EXTENSIONS
    result: set[str] = set()
    for item in raw.split(","):
        ext = item.strip().lower()
        if not ext:
            continue
        result.add(ext if ext.startswith(".") else f".{ext}")
    return result


def build_provider(config: ProviderConfig) -> MimoProvider:
    """Build the configured live provider."""

    if config.provider != "mimo":
        raise ProviderError(f"Unsupported provider: {config.provider}")
    return MimoProvider(config)


def cmd_ingest(args: argparse.Namespace) -> int:
    """Handle the ingest subcommand."""

    stats = build_index(
        root=args.path,
        output_dir=args.output,
        extensions=parse_extensions(args.extensions),
        max_file_bytes=args.max_file_bytes,
        max_chars=args.max_chars,
    )
    print("Index created")
    print(f"  root: {stats.root}")
    print(f"  files: {stats.files_indexed}")
    print(f"  chunks: {stats.chunks_indexed}")
    print(f"  characters: {stats.total_characters}")
    print(f"  output: {Path(args.output).resolve() / 'index.json'}")
    return 0


def cmd_ask(args: argparse.Namespace) -> int:
    """Handle the ask subcommand."""

    index = LocalIndex.load(args.index)
    provider = None if args.mock else build_provider(load_config())
    try:
        result = answer_question(
            index=index,
            question=args.question,
            provider=provider,
            top_k=args.top_k,
            max_context_chars=args.max_context_chars,
            mock=args.mock,
        )
    except (ProviderError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    print(result.answer)
    if args.show_sources:
        print("\nSources:")
        for item in result.retrieved:
            chunk = item.chunk
            print(f"- {chunk.path}:{chunk.start_line}-{chunk.end_line} score={item.score:.2f}")
    return 0


def cmd_report(args: argparse.Namespace) -> int:
    """Handle the report subcommand."""

    index = LocalIndex.load(args.index)
    path = write_project_report(index, args.output)
    print(f"Report written to {path.resolve()}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    """Build the CLI parser."""

    parser = argparse.ArgumentParser(
        prog="repo-pilot",
        description="Local-first long-context coding and document agent.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    ingest = subparsers.add_parser("ingest", help="Index a folder of code or documents.")
    ingest.add_argument("--path", required=True, help="Folder to index.")
    ingest.add_argument("--output", default=".repo_pilot_index", help="Index output directory.")
    ingest.add_argument(
        "--extensions",
        default=None,
        help="Comma-separated extensions to index, for example .py,.md,.ts.",
    )
    ingest.add_argument("--max-file-bytes", type=int, default=512_000)
    ingest.add_argument("--max-chars", type=int, default=6000)
    ingest.set_defaults(func=cmd_ingest)

    ask = subparsers.add_parser("ask", help="Ask a question over an existing index.")
    ask.add_argument("--index", default=".repo_pilot_index", help="Index directory.")
    ask.add_argument("--question", required=True, help="Question to ask.")
    ask.add_argument("--top-k", type=int, default=6)
    ask.add_argument("--max-context-chars", type=int, default=24000)
    ask.add_argument("--mock", action="store_true", help="Use deterministic offline mock response.")
    ask.add_argument("--show-sources", action="store_true", help="Print retrieved sources.")
    ask.set_defaults(func=cmd_ask)

    report = subparsers.add_parser("report", help="Generate a provider-evaluation report.")
    report.add_argument("--index", default=".repo_pilot_index", help="Index directory.")
    report.add_argument("--output", default="provider_evaluation_report.md", help="Report output file.")
    report.set_defaults(func=cmd_report)

    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint."""

    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
