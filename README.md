# automatic-journey

A tiny Python CLI to run declarative YAML "journeys" made of steps like `log`, `wait`, and `http`.

## Install

```bash
pip install -e .[dev]
```

## Usage

```bash
automatic-journey examples/hello.yml --var name=Alice
```

## Develop

Run tests:

```bash
pytest
```
