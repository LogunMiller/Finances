# Local AI Financial Tracker

A fully offline, privacy-first financial tracking architecture built in Python. This system parses raw CSV transaction data, performs standard financial aggregations locally, and utilizes local LLMs (via Ollama) to generate strategic spending insights without ever sending your financial data to the cloud.

## System Architecture

The project is modularized into distinct layers:
* `models.py`: Defines the strict data structures for incoming CSV rows.
* `engine.py`: The offline computation engine. Handles file I/O and calculates balances, total income, and categorized expense breakdowns.
* `analyzer.py`: The AI interface. Packages the calculated metrics into a prompt and queries a local Ollama model.
* `config.py`: Centralized configuration for file paths, model selection, and API endpoints.
* `main.py`: The central orchestrator that executes the pipeline.

## Prerequisites

1. **Python 3.8+**
2. **Ollama:** You must have [Ollama](https://ollama.com/) installed and running locally.
3. **Local AI Model:** Pull your preferred model (e.g., Llama 3.2) before running the tracker:
   ```bash
   ollama pull llama3.2
