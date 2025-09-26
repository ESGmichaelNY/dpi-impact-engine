.PHONY: help install dev test clean

# Default target
help:
	@echo "DPI Impact Engine - Available commands:"
	@echo ""
	@echo "  install    Install Python dependencies"
	@echo "  dev        Run development server"
	@echo "  test       Run tests"
	@echo "  clean      Clean temporary files"

# Install dependencies
install:
	pip install -r requirements.txt

# Run development server
dev:
	cd app && python main.py

# Run tests
test:
	pytest tests/

# Clean temporary files
clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
