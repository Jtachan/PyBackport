"""Test the TOML reader on both sides of the Python 3.11 boundary."""

from io import BytesIO

import pytest

from py_back import tomllib


def test_loads():
    """Parse a TOML table from a string."""
    assert tomllib.loads("[server]\nport = 8000") == {"server": {"port": 8000}}


def test_load():
    """Pass parse_float through to the parser for binary streams."""
    stream = BytesIO(b"price = 1.50")
    assert tomllib.load(stream, parse_float=str) == {"price": "1.50"}


def test_invalid_toml():
    """Expose the parser's exception so callers can handle invalid input."""
    with pytest.raises(tomllib.TOMLDecodeError):
        tomllib.loads("key =")
