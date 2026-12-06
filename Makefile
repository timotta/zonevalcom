build:
	python build.py

# Builds docs/ with the API host pointing at the local API (cargo run in ../api).
# docs/ is the deployed artifact: run `make build` again before committing/pushing.
build-local:
	ZONEVAL_API_HOST=http://localhost:8080 python build.py

run: build
	cd docs && python -m http.server 8000

# Serves docs/ built against the local API; site on http://localhost:8000
run-local: build-local
	cd docs && python -m http.server 8000