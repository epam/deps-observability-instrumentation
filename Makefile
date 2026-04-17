CI_PIPELINE_ID ?= latest
REPOSITORY_URL ?= artifactory_host/epm-deps-docker
APP_NAME=artifactory_host/epm-deps-docker/ci/deps_observability_instrumentation:$(CI_PIPELINE_ID)
PROJECT_DIRECTORY_NAME=deps_observability_instrumentation
HOST_UID=$(shell id -u ${USER})
HOST_GID=$(shell id -g ${USER})
HOST_UGID=$(HOST_UID):$(HOST_GID)

NO_DEV_DOCKER_IMAGE = observability_instrumentation
DEV_DOCKER_IMAGE=$(APP_NAME)
# Redefined variables for container_exec function from Makefile.poetry
PYPROJECT_TOML_VOLUME_PASSING = -v '$(shell pwd)/pyproject.toml:/app/pyproject.toml'
POETRY_LOCK_VOLUME_PASSING = -v '$(shell pwd)/poetry.lock:/app/poetry.lock'
REQUIREMENTS_TXT_VOLUME_PASSING = -v '$(shell pwd)/requirements.txt:/app/requirements.txt'
CODE_VOLUME_PASSING = -v $(PWD)/$(PROJECT_DIRECTORY_NAME):/app/$(PROJECT_DIRECTORY_NAME) -v $(PWD)/tests:/app/tests -v $(PWD)/setup.cfg:/app/setup.cfg

.PHONY: build-tests
build-tests:
	@#@ Build project for tests
	docker build --build-arg REPOSITORY_URL=$(REPOSITORY_URL) -t $(APP_NAME) --target develop .

.PHONY: poetry-bash
poetry-bash:
	@#@ Run poetry environment
	docker run -v $(PWD):/app --rm -i -t $(APP_NAME) bash

.PHONY: mypy-check
mypy:
	@#@ Run typechecking using mypy
	docker run $(CODE_VOLUME_PASSING) -t --rm $(APP_NAME) mypy $(PROJECT_DIRECTORY_NAME)

.PHONY: lint
lint:
	@#@ Run linter
	docker run $(CODE_VOLUME_PASSING) -t --rm $(APP_NAME) flake8 $(PROJECT_DIRECTORY_NAME)

.PHONY: format
format:
	@#@ Run formatting using black and isort
	docker run $(CODE_VOLUME_PASSING) --rm -i -t $(APP_NAME) sh -c "black -l 120 /app/$(PROJECT_DIRECTORY_NAME) /app/tests && isort /app/$(PROJECT_DIRECTORY_NAME) /app/tests"

.PHONY: format-check
format-check:
	@#@ Run formatting using black and isort
	docker run $(CODE_VOLUME_PASSING) -t --rm $(APP_NAME) sh -c "black -l 120 /app/$(PROJECT_DIRECTORY_NAME) /app/tests --check && isort /app/$(PROJECT_DIRECTORY_NAME) /app/tests --check"

.PHONY: tests
tests:
	docker run $(CODE_VOLUME_PASSING) --env-file ./.test.env -t --rm $(APP_NAME) coverage run -m pytest -vv -s tests/

.PHONY: shell
shell:
	docker run $(CODE_VOLUME_PASSING) --env-file ./.test.env -t --rm -i $(APP_NAME) bash

.PHONY: tests-with-coverage
tests-with-coverage:
	@#@ Test coverage
	docker run $(CODE_VOLUME_PASSING) --env-file ./.test.env -t --rm $(APP_NAME) \
	 sh -c "coverage run -m pytest tests/ && coverage report -m"

.PHONY: ci
ci: | build-tests format-check lint mypy tests-with-coverage
	@#@ Run CI checks
	@echo "Done"

.PHONY: build-no-dev
build-no-dev:
	docker build --cache-from $(APP_NAME) --target build -t $(NO_DEV_DOCKER_IMAGE):latest .

