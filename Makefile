build:
	python build.py

# Builds into docs-local/ (gitignored) with the API host pointing at the
# local API (cargo run in ../api). docs/ — the GitHub Pages artifact — is
# never touched by local builds, so it can never go out invalid.
build-local:
	rm -rf docs-local
	ZONEVAL_API_HOST=http://localhost:8080 python build.py docs-local

run: build
	cd docs && python -m http.server 8000

# Serves the local build; site on http://localhost:8000
run-local: build-local
	cd docs-local && python -m http.server 8000