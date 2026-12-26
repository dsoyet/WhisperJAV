import sys
from pathlib import Path

import pytest

from whisperjav.cache import whisperjav_cache_root


@pytest.mark.parametrize("platform, expected", [
    ("win32", "local/WhisperJAV/Cache"),
    ("darwin", "Library/Caches/WhisperJAV"),
    ("linux", "xdg/whisperjav"),
])
def test_cache_root(monkeypatch, tmp_path, platform, expected):
    monkeypatch.setattr(sys, "platform", platform)
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    monkeypatch.delenv("WHISPERJAV_CACHE_DIR", raising=False)
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "local"))
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "xdg"))
    assert whisperjav_cache_root() == tmp_path / expected
    if platform == "linux":
        monkeypatch.delenv("XDG_CACHE_HOME")
        assert whisperjav_cache_root() == tmp_path / ".cache/whisperjav"
    monkeypatch.setenv("WHISPERJAV_CACHE_DIR", str(tmp_path / "custom"))
    assert whisperjav_cache_root() == tmp_path / "custom"
