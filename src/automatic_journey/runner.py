from __future__ import annotations

import time
from typing import Any, Callable, Dict
import requests


class StepRegistry:
    def __init__(self) -> None:
        self._steps: Dict[str, Callable[[dict, dict], None]] = {}

    def register(self, name: str, func: Callable[[dict, dict], None]) -> None:
        if name in self._steps:
            raise ValueError(f"Step '{name}' already registered")
        self._steps[name] = func

    def get(self, name: str) -> Callable[[dict, dict], None]:
        try:
            return self._steps[name]
        except KeyError as exc:
            raise KeyError(f"Unknown step '{name}'") from exc


registry = StepRegistry()


def step(name: str) -> Callable[[Callable[[dict, dict], None]], Callable[[dict, dict], None]]:
    def decorator(func: Callable[[dict, dict], None]) -> Callable[[dict, dict], None]:
        registry.register(name, func)
        return func

    return decorator


@step("log")
def step_log(params: dict, variables: dict) -> None:
    message = str(params.get("message", ""))
    resolved = substitute_vars(message, variables)
    print(resolved)


@step("wait")
def step_wait(params: dict, variables: dict) -> None:  # noqa: ARG001
    seconds = float(params.get("seconds", 0))
    if seconds < 0:
        raise ValueError("wait.seconds cannot be negative")
    time.sleep(seconds)


@step("http")
def step_http(params: dict, variables: dict) -> None:
    method = str(params.get("method", "GET")).upper()
    url = substitute_vars(str(params["url"]), variables)
    headers = {k: substitute_vars(str(v), variables) for k, v in (params.get("headers") or {}).items()}
    data = params.get("data")
    json_body = params.get("json")

    response = requests.request(method, url, headers=headers, data=data, json=json_body, timeout=30)

    expect = params.get("expect") or {}
    status = expect.get("status")
    if status is not None and response.status_code != int(status):
        raise AssertionError(f"Expected status {status}, got {response.status_code}")


def substitute_vars(template: str, variables: dict) -> str:
    out = template
    for k, v in variables.items():
        out = out.replace(f"{{{{{k}}}}}", str(v))
    return out


def run_journey(spec: dict[str, Any], variables: dict[str, Any] | None = None) -> None:
    if not isinstance(spec, dict):
        raise TypeError("Journey spec must be a mapping")
    variables = dict(variables or {})

    steps = spec.get("steps")
    if not isinstance(steps, list):
        raise ValueError("spec.steps must be a list")

    for idx, step_spec in enumerate(steps, start=1):
        if not isinstance(step_spec, dict) or len(step_spec) != 1:
            raise ValueError(f"Invalid step at index {idx}")
        name, params = next(iter(step_spec.items()))
        func = registry.get(name)
        func(params or {}, variables)
