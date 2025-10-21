.PHONY: help setup start stop restart logs status clean ingest example-basic example-rag example-advanced install validate health

help:
	@echo "LLM RAG API - Available Commands"
	@echo "================================="
	@echo ""
	@echo "Setup & Installation:"
	@echo "  make setup        - Complete setup (create .env, install deps)"
	@echo "  make install      - Install Python dependencies"
	@echo "  make validate     - Validate setup configuration"
	@echo ""
	@echo "Service Management:"
	@echo "  make start        - Start all services"
	@echo "  make stop         - Stop all services"
	@echo "  make restart      - Restart all services"
	@echo "  make status       - Show service status"
	@echo "  make logs         - Show service logs (Ctrl+C to exit)"
	@echo "  make health       - Check service health"
	@echo ""
	@echo "Document Management:"
	@echo "  make ingest       - Ingest documents from local_data/"
	@echo ""
	@echo "Examples:"
	@echo "  make example-basic    - Run basic OpenAI SDK example"
	@echo "  make example-rag      - Run RAG context example"
	@echo "  make example-advanced - Run advanced features example"
	@echo ""
	@echo "Cleanup:"
	@echo "  make clean        - Stop services and remove volumes"
	@echo ""

setup:
	@echo "Setting up LLM RAG API..."
	@if [ ! -f .env ]; then \
		cp .env.example .env; \
		echo "✓ Created .env file from .env.example"; \
		echo "⚠️  Please edit .env and add your API keys!"; \
	else \
		echo "✓ .env file already exists"; \
	fi
	@mkdir -p local_data qdrant_storage
	@echo "✓ Created data directories"
	@$(MAKE) install

install:
	@echo "Installing Python dependencies..."
	@pip install -r requirements.txt
	@echo "✓ Dependencies installed"

validate:
	@echo "Validating setup..."
	@python validate_setup.py

start:
	@echo "Starting services..."
	@docker-compose up -d
	@echo ""
	@echo "✓ Services starting..."
	@echo "  PrivateGPT: http://localhost:8001"
	@echo "  Qdrant:     http://localhost:6333"
	@echo ""
	@echo "Waiting for services to be ready (this may take 30-60 seconds)..."
	@sleep 10
	@$(MAKE) status

stop:
	@echo "Stopping services..."
	@docker-compose down
	@echo "✓ Services stopped"

restart:
	@$(MAKE) stop
	@$(MAKE) start

logs:
	@docker-compose logs -f

status:
	@echo "Service Status:"
	@echo "==============="
	@docker-compose ps

health:
	@python health_check.py

clean:
	@echo "⚠️  This will stop services and remove all data volumes!"
	@echo "Press Ctrl+C to cancel, or wait 5 seconds to continue..."
	@sleep 5
	@docker-compose down -v
	@echo "✓ Services stopped and volumes removed"

ingest:
	@echo "Ingesting documents from local_data/..."
	@python examples/ingest_documents.py

example-basic:
	@echo "Running basic OpenAI SDK example..."
	@python examples/basic_openai_example.py

example-rag:
	@echo "Running RAG context example..."
	@python examples/rag_context_example.py

example-advanced:
	@echo "Running advanced features example..."
	@python examples/advanced_features.py
