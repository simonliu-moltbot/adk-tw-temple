IMAGE_NAME=adk-tw-temple
CONTAINER_NAME=adk-tw-temple
PORT=8000

# Load .env file if exists (for local development)
ifneq (,$(wildcard ./.env))
    include .env
    export
endif

.PHONY: build run dev stop clean

build:
	docker build -t $(IMAGE_NAME) .

run:
	docker run -d -p $(PORT):8000 --name $(CONTAINER_NAME) -e GOOGLE_API_KEY=$(GOOGLE_API_KEY) $(IMAGE_NAME)
	@echo "Running at http://localhost:$(PORT)"

dev:
	adk web . --reload_agents

stop:
	docker stop $(CONTAINER_NAME) || true
	docker rm $(CONTAINER_NAME) || true

clean: stop
	docker rmi $(IMAGE_NAME) || true
