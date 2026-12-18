.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1486 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1486 demo
grafico:
	./bin/ara1486 grafico assets/grafico.svg
serve:
	./bin/ara1486 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1486 grafico /tmp/ara1486-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1486-grafico-check.svg
	./bin/ara1486 demo > /dev/null
	./bin/ara1486 atlas exemplo/agencies.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
