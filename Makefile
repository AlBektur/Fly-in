
install:
	uv sync

run:
	uv run game

debug:
	echo "fuck off"
lint:
	.venv/bin/flake8 *.py
	.venv/bin/mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports\
	--disallow-untyped-defs--check-untyped-defs

clean:
	rm -rf __pycache__ */__pycache__ .mypy_cache

.PHONY install run debug lint
