# GEMINI.md

## Git Commit Best Practices

Before any `git commit` operation, execute the following steps without omission:

1.  **Format Code**: `uv run ruff format .`
2.  **Lint Code**: `uv run ruff check . --fix`
3.  **Check Status**: `git status`
4.  **Add Files**: `git add <files>`
5.  **Commit**: `git commit -m "Your message"`

Note: This project uses `uv` for package management and `ruff` for linting/formatting.
