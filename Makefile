
.PHONY: test behave run load fmt lint

test:
	pytest -v --cov=src --cov-report=term-missing --cov-report=html

behave:
	behave

run:
	python -m flask run --debug

load:
	locust -f locustfile.py --host=http://localhost:5000

fmt:
	black src tests

lint:
	flake8 src tests
