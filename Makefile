.PHONY: sync format lint build check clean

ARGS := $(wordlist 2,$(words $(MAKECMDGOALS)),$(MAKECMDGOALS))

run:
	codon run main.codon $(ARGS)

sync:
	uv sync --group dev

format:
	uv run ruff format build.py

lint:
	uv run ruff check build.py
	uv run ty check build.py

build:
	uv run python build.py

check: lint build

test:
	uv run pytest tests

clean:
	rm -f codcat
	rm -rf .ruff_cache

%:
	@:
