"""Make scripts/images.py importable, and keep every test off the network and the shell's Azure
settings."""

import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import images  # noqa: E402


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    """Fail any test that would download or run git against a remote."""

    def refuse(*args, **kwargs):
        raise AssertionError(f"a test reached the network: {args!r}")

    monkeypatch.setattr(images, "download", refuse)
    monkeypatch.setattr(images, "git_network", refuse)


@pytest.fixture(autouse=True)
def clean_azure_environment(monkeypatch):
    """No AZURE_IMAGES_* override from the shell reaches a test unless it sets one."""
    for key in [k for k in os.environ if k.startswith("AZURE_IMAGES_")]:
        monkeypatch.delenv(key)


@pytest.fixture
def catalogue():
    return images.load_catalogue()
