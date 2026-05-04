.PHONY: install test lint ingest-demo ask-demo report-demo

install:
	pip install -e ".[dev]"

test:
	pytest

lint:
	ruff check src tests

ingest-demo:
	repo-pilot ingest --path examples/sample_docs --output .repo_pilot_index

ask-demo:
	repo-pilot ask --index .repo_pilot_index --question "Summarize the project architecture" --mock

report-demo:
	repo-pilot report --index .repo_pilot_index --output provider_evaluation_report.md
