"""Platform defaults for WhisperJAV's own caches, independent of model stores."""

import os
import sys
from pathlib import Path


def whisperjav_cache_root() -> Path:
    """Resolve the root without creating it. WHISPERJAV_CACHE_DIR takes precedence."""
    override = os.environ.get("WHISPERJAV_CACHE_DIR")
    if override:
        return Path(override).expanduser()
    if sys.platform == "win32":
        local = os.environ.get("LOCALAPPDATA")
        base = Path(local) if local else Path.home() / "AppData" / "Local"
        return base / "WhisperJAV" / "Cache"
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Caches" / "WhisperJAV"
    xdg = os.environ.get("XDG_CACHE_HOME")
    return (Path(xdg) if xdg else Path.home() / ".cache") / "whisperjav"
