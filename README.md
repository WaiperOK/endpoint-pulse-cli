# http-healthcheck-cli

Minimal HTTP/HTTPS healthcheck CLI (status + latency).

## Install (dev)

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -e .
```

## Usage

```bash
http-healthcheck-cli --help
```

## Tests

```bash
python -m unittest discover -s tests
```
