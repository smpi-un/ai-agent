# AI Agent Project

This project demonstrates the use of the Microsoft `agent-framework` (with OpenAI support) to create single-agent and multi-agent workflows.

## Prerequisites

- Python 3.12+
- `uv` package manager (recommended)
- OpenAI API Key

## Setup

1.  Install dependencies:
    ```bash
    uv sync
    ```
2.  Configure environment:
    - Copy `.env` template (if available) or create one.
    - Set `OPENAI_API_KEY` and optionally `OPENAI_MODEL` in `.env`.

## Usage

### 1. Single Agent (HaikuBot)
Runs a simple CLI agent that generates a haiku.
```bash
uv run main.py
```

### 2. Dev UI (Single Agent)
Runs a local web server to interact with the agent via a GUI.
```bash
uv run server.py
```
Open the displayed URL (e.g., `http://localhost:8000`) in your browser.

### 3. Novel Writing Team (Multi-Agent)
Runs a sophisticated multi-agent team to write a novel from a concept.
**Workflow**: Writer -> Editor -> Marketing Group (Titler, Copywriter, Marketer in parallel).
```bash
uv run novel_team.py
```
Open the Dev UI to interact with the team Manager/Workflow.

## Development

### Code Quality
This project uses `ruff` for formatting and linting.

- **Format**: `uv run ruff format .`
- **Lint**: `uv run ruff check . --fix`

See `GEMINI.md` for the complete pre-commit checklist.
