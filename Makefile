.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1494 demo
grafico:
	./bin/ara1494 grafico assets/grafico.svg
serve:
	./bin/ara1494 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1494 grafico /tmp/ara1494-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1494-grafico-check.svg
	./bin/ara1494 demo > /dev/null
	./bin/ara1494 board exemplo/missions.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
