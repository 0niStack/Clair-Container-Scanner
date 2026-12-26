IMAGE ?= docker.io/library/ubuntu:20.04
COMPOSE ?= docker compose

.PHONY: install up logs scan down clean

install:
	./scripts/install-clairctl.sh

up:
	$(COMPOSE) up -d

logs:
	$(COMPOSE) logs -f clair

scan:
	./scripts/scan.sh $(IMAGE)

down:
	$(COMPOSE) down

clean:
	$(COMPOSE) down -v
