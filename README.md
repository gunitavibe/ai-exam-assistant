# ai-exam-assistant

An AI-powered exam assistant that generates structured answers based on marks using a multi-agent pipeline and local LLMs.

## Features
- Multi-agent architecture (Classifier, Planner, Generator, Evaluator)
- FastAPI backend
- Local LLM support (LM Studio / Ollama)
- Caching for faster responses
- Simple frontend UI

## Tech Stack
- Python (FastAPI)
- Local LLM (Gemma / Mistral)
- HTML + JS (Frontend)

## Run Locally

```bash
pip install fastapi uvicorn requests
python -m uvicorn backend.main:app --reload
