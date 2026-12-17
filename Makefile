.PHONY: setup
setup:
	uv sync --locked --python 3.11

.PHONY: test refresh
test:
	uv run --locked pytest -q

refresh:
	PYTHONPATH=src uv run --locked python -m dialogue_lab.overlap
	PYTHONPATH=src uv run --locked python -m dialogue_lab.render
