# endpoint-pulse-cli

Endpoint healthcheck and latency probe CLI.

## Overview

Probe HTTP/HTTPS endpoints for status and response latency from the terminal.

## Why This Exists

Ideal for synthetic checks, quick diagnostics, and lightweight uptime scripts.

## Features

- Single and batch URL probing
- Status code + latency metrics
- GET and HEAD probing modes
- JSON output for automation pipelines

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -e .
```

## Quick Start

```bash
endpoint-pulse-cli https://example.com https://api.github.com
endpoint-pulse-cli --file urls.txt --json
```

## Development

```bash
python -m pip install -U pip
python -m pip install -e . ruff build
ruff check src tests
PYTHONPATH=src python -m unittest discover -s tests
python -m build
```

## CI

This repository uses GitHub Actions for linting, test execution, and package build validation on every push and pull request.

## Security Notes

- Treat this repository as a developer utility, not a hosted auth platform.
- Review outputs before making security decisions in production environments.
