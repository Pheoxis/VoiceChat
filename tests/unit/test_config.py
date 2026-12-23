"""Unit tests for application configuration."""

from __future__ import annotations

import os
from collections.abc import Iterator
from unittest.mock import patch

import pytest

from app.core.config import Settings, get_settings


@pytest.fixture
def clean_env() -> Iterator[None]:
    """Isolate Settings from ambient environment variables."""
    keys = [
        "APP_NAME",
        "APP_VERSION",
        "ENVIRONMENT",
        "DEBUG",
        "HOST",
        "PORT",
        "LOG_LEVEL",
        "LOG_DIR",
    ]
    with patch.dict(os.environ, {}, clear=False):
        for key in keys:
            os.environ.pop(key, None)
        get_settings.cache_clear()
        yield
        get_settings.cache_clear()


def test_default_settings(clean_env: None) -> None:
    settings = Settings(_env_file=None)
    assert settings.app_name == "Voice_chat_YP"
    assert settings.app_version == "0.1.0"
    assert settings.host == "127.0.0.1"
    assert settings.port == 8000
    assert settings.debug is False
    assert settings.log_level == "INFO"


def test_settings_from_environment(clean_env: None) -> None:
    os.environ["APP_NAME"] = "TestService"
    os.environ["HOST"] = "127.0.0.1"
    os.environ["PORT"] = "9000"
    os.environ["LOG_LEVEL"] = "DEBUG"
    os.environ["DEBUG"] = "true"

    settings = Settings(_env_file=None)
    assert settings.app_name == "TestService"
    assert settings.port == 9000
    assert settings.log_level == "DEBUG"
    assert settings.debug is True


def test_get_settings_is_cached(clean_env: None) -> None:
    first = get_settings()
    second = get_settings()
    assert first is second


def test_invalid_port_rejected(clean_env: None) -> None:
    from pydantic import ValidationError

    with pytest.raises(ValidationError):
        Settings(_env_file=None, port=70000)
