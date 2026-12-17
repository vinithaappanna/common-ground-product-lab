.PHONY: setup
setup:
	uv sync --locked --python 3.11

.PHONY: test refresh
test:
	uv run --locked pytest -q tests

refresh:
	PYTHONPATH=src uv run --locked python -m dialogue_lab.refresh

.PHONY: dashboard check
dashboard:
	uv run --locked --group dashboard streamlit run app/streamlit_app.py

check:
	uv run --locked ruff format --check src tests app
	uv run --locked ruff check src tests app
	uv run --locked mypy src
	uv run --locked pytest -q tests
