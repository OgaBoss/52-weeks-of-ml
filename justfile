# Use `just <recipe>` to run common tasks. All commands use uv's project venv.

set dotenv-load := false
set shell := ["bash", "-cu"]

@default:
    just --list

setup:
    uv sync

run:
    uv run python main.py

lab:
    uv run jupyter lab --ip=0.0.0.0 --port=8888 --no-browser --NotebookApp.token=''

fmt:
    uv run black .
    uv run ruff check --fix .

lint:
    uv run ruff check .
    uv run mypy . || true

test:
    uv run pytest -q

shell:
    uv run bash

# Week 1 helpers
week1-train path="WEEK-1/data/train.csv" target="SalePrice" out="WEEK-1/models/linreg.joblib":
    uv run python WEEK-1/src/train.py --csv {{path}} --target {{target}} --out {{out}}

week1-eval model="WEEK-1/models/linreg.joblib" path="WEEK-1/data/train.csv" target="SalePrice":
    uv run python WEEK-1/src/evaluate.py --model {{model}} --csv {{path}} --target {{target}}

precommit-install:
    uv run pre-commit install --install-hooks

precommit-run:
    uv run pre-commit run --all-files
