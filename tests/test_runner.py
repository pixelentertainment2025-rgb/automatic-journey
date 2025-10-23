from __future__ import annotations

import builtins
import io
import sys
from contextlib import redirect_stdout

import pytest

from automatic_journey.runner import run_journey


def capture_stdout(func, *args, **kwargs) -> str:
    buf = io.StringIO()
    with redirect_stdout(buf):
        func(*args, **kwargs)
    return buf.getvalue()


def test_log_and_wait(monkeypatch):
    # Speed up wait by monkeypatching time.sleep
    import automatic_journey.runner as r

    monkeypatch.setattr(r.time, "sleep", lambda s: None)

    spec = {
        "steps": [
            {"log": {"message": "Hello, {{name}}"}},
            {"wait": {"seconds": 0.05}},
        ]
    }

    out = capture_stdout(run_journey, spec, {"name": "World"}).strip()
    assert out == "Hello, World"


def test_http_expect_status(requests_mock):
    requests_mock.get("https://api.example.test/ping", text="pong", status_code=200)

    spec = {
        "steps": [
            {
                "http": {
                    "method": "GET",
                    "url": "https://api.example.test/ping",
                    "expect": {"status": 200},
                }
            }
        ]
    }

    run_journey(spec, {})


def test_http_expect_status_fail(requests_mock):
    requests_mock.get("https://api.example.test/ping", text="pong", status_code=500)

    spec = {
        "steps": [
            {
                "http": {
                    "method": "GET",
                    "url": "https://api.example.test/ping",
                    "expect": {"status": 200},
                }
            }
        ]
    }

    with pytest.raises(AssertionError):
        run_journey(spec, {})
