# AI Code Review Assistant

A portfolio-ready Python code review web app combining deterministic static analysis with optional LLM-assisted review.

## Features

- Paste Python source or upload a `.py` file.
- Python AST checks for syntax errors, `eval`, `exec`, bare `except`, and oversized functions.
- Ruff lint diagnostics.
- Bandit security diagnostics.
- Optional OpenAI-compatible Chat Completions endpoint for contextual review.
- Severity labels, line numbers, code-health score, and Markdown report download.
- FastAPI REST API and responsive browser UI.
- Automated tests.

> **Safety:** Submitted code is analyzed as text and is never executed by this application. Do not submit credentials, API keys, proprietary code, or other secrets. Static and AI findings can be incomplete or incorrect; validate them before changing production code. This is a Python-only MVP.

## Run in GitHub Codespaces

Open this repository in Codespaces, then run:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```

Codespaces should show a forwarded port notification for **8000**. Open the forwarded URL. API documentation is available at `/docs`.

If `python` is unavailable, try `python3`.

## Optional LLM configuration

The application works without an LLM key. Static analysis is enabled by default.

To enable an OpenAI-compatible chat completions endpoint:

1. Copy `.env.example` to `.env`.
2. Set `LLM_ENABLED=true`.
3. Set `LLM_API_KEY`, `LLM_BASE_URL`, and `LLM_MODEL` for your provider.
4. Restart the server.

Example for an OpenAI-compatible endpoint:

```env
LLM_ENABLED=true
LLM_API_KEY=your_key_here
LLM_BASE_URL=https://api.openai.com/v1
LLM_MODEL=gpt-4o-mini
```

Never commit `.env`. The frontend checkbox requests AI review, but the backend only calls the provider when LLM configuration is enabled.

## API

- `GET /api/health` — health check
- `POST /api/review` — JSON body: `{"code":"print('hello')","filename":"hello.py","use_ai":true}`
- `POST /api/review-file` — multipart upload with `file` and optional `use_ai`
- `POST /api/report` — generate a Markdown report from a review result
- `GET /docs` — interactive Swagger API docs

## Run tests

```bash
pytest -q
```

## Push to GitHub

```bash
git init
git add .
git commit -m "Build AI Code Review Assistant"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/AI-Code-Review-Assistant.git
git push -u origin main
```

If the repository already has a remote, inspect it with `git remote -v` and do not add a duplicate remote.

## Current limitations / next improvements

- Python files only; multi-file project upload is a future feature.
- AST checks are intentionally small and educational, not a complete bug detector.
- Ruff and Bandit are best-effort static analyzers; verify findings.
- AI output is advisory and may hallucinate. It does not prove correctness.
- Add authentication, rate limiting, persistent review history, CI integration, and more tests before public production deployment.
