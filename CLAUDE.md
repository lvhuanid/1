# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development Commands

This project uses **uv** as its package manager with Python 3.13.

```bash
# Install/sync dependencies
uv sync

# Run the main script
uv run main.py

# Add a new dependency
uv add <package-name>

# Run a Python REPL with project dependencies
uv run python
```

There are no tests, linters, or build steps configured yet.

## Architecture

This is a small Python utility that sends messages to a **Feishu (飞书/Lark)** group chat via a bot webhook.

### Core flow
[main.py](main.py) is the single entry point. It:
1. Loads environment variables from `.env` via `python-dotenv`
2. Reads `FEISHU_WEBHOOK_URL` from the environment
3. POSTs a JSON payload to the Feishu webhook endpoint using the `requests` library

### Dependencies (pyproject.toml)
- **requests** — HTTP client used to call the Feishu webhook
- **python-dotenv** — loads `.env` file into `os.environ`
- **lark-oapi** — Feishu/Lark Open API SDK (not yet used in main.py, likely for future API integration beyond webhooks)
- **ebooklib** — EPUB file processing library (not yet used in main.py)

### Configuration
- `.env` — contains `FEISHU_WEBHOOK_URL` (git-ignored, must not be committed)
- `.python-version` — pins Python to 3.13
- `.claude/settings.local.json` — proxy settings for HTTP/HTTPS (`127.0.0.1:7890`)

### Git-ignored files
- `.env` is in `.gitignore` and should remain so — it contains the live webhook secret
- `.venv/` is git-ignored (standard virtual environment)
