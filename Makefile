.PHONY: deps lint test run

deps:
	pip install -r requirements.txt
	pip install -r test_requirements.txt

lint:
	flake8 hello_world test

test:
	PYTHONPATH=. python -m pytest --verbose -s

run:
	python main.py

docker_build:
	docker build -t hello-world-printer .

docker_run: docker_build
	docker run \
		--name hello-world-printer-dev \
		-p 5000:5000 \
		-d hello-world-printer

.PHONY: docker_build docker_run docker_push
TAG ?= $(TAGNAME)

docker_push:
	@test -n "$$USERNAME" && test -n "$$DOCKER_PASSWORD" && test -n "$(TAG)" || { echo "Brak zmiennych Docker Hub"; exit 1; }
	@printf '%s\n' "$$DOCKER_PASSWORD" | docker login -u "$$USERNAME" --password-stdin
	docker tag hello-world-printer:latest "$(TAG)"
	docker push "$(TAG)"

.PHONY: test_smoke
test_smoke:
	curl --fail --show-error --silent --max-time 10 http://127.0.0.1:5000/
