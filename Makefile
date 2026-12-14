SHELL := /bin/bash

.PHONY: fmt validate docker-build plan

fmt:
	cd terraform && terraform fmt -recursive

validate:
	cd terraform && terraform init -backend=false && terraform validate

docker-build:
	docker build -t catalog:local app/catalog
	docker build -t orders:local app/orders

plan:
	cd terraform && terraform init && terraform plan
