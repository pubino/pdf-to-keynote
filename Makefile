.PHONY: setup check shortcut sign verify

setup:
	uv sync --locked --python 3.14

check:
	.venv/bin/ruff check tests
	.venv/bin/ruff format --check tests
	.venv/bin/mypy tests
	.venv/bin/python -m unittest discover -s tests -v

shortcut:
	mkdir -p build
	plutil -convert binary1 -o build/unsigned.shortcut "PDF to Keynote.plist"

sign: check shortcut
	shortcuts sign --mode anyone --input build/unsigned.shortcut --output "build/PDF to Keynote.shortcut"
	$(MAKE) verify

verify:
	.venv/bin/python tests/verify_mac.py "build/PDF to Keynote.shortcut"
	shasum -a 256 "build/PDF to Keynote.shortcut"
