# Contributing

## Pre-commit Hooks

This project uses [pre-commit](https://pre-commit.com) to enforce code quality on every commit.

### Installation

```bash
pip install pre-commit
pre-commit install
```

### Manual Run

```bash
pre-commit run --all-files
```

### What Runs Automatically

Hooks run automatically on `git commit`. They include:

- **General**: trailing whitespace, end-of-file fixer, YAML validation, large file check, private key detection
- **Backend (Python)**: Ruff linting and formatting
- **Frontend (TypeScript/React)**: ESLint and Prettier
