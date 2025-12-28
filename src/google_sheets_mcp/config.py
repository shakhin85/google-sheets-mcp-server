"""Configuration management for Google Sheets MCP Server."""

import json
import os
from pathlib import Path
from typing import Any

from .formatter import OutputFormat


class Config:
    """Configuration manager for the server."""

    DEFAULT_CONFIG = {
        "output_format": "compact",  # minimal, compact, standard, detailed
        "auth": {"prefer_service_account": True, "config_dir": "~/.config/google-sheets-mcp"},
    }

    def __init__(self, config_path: Path | None = None):
        self.config_path = config_path or (
            Path.home() / ".config" / "google-sheets-mcp" / "config.json"
        )
        self.config = self._load_config()

    def _load_config(self) -> dict[str, Any]:
        """Load configuration from file or create default."""
        if self.config_path.exists():
            try:
                with open(self.config_path) as f:
                    user_config = json.load(f)
                    # Merge with defaults
                    config = self.DEFAULT_CONFIG.copy()
                    config.update(user_config)
                    return config
            except Exception:
                pass
        return self.DEFAULT_CONFIG.copy()

    def save_config(self):
        """Save current configuration to file."""
        self.config_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.config_path, "w") as f:
            json.dump(self.config, f, indent=2)

    @property
    def output_format(self) -> str:
        """Get output format setting."""
        format_str = self.config.get("output_format", "compact")
        # Allow environment variable override
        return os.environ.get("SHEETS_MCP_FORMAT", format_str)

    @output_format.setter
    def output_format(self, value: str):
        """Set output format."""
        if value.lower() not in [f.value for f in OutputFormat]:
            raise ValueError(
                f"Invalid format: {value}. Must be one of: minimal, compact, standard, detailed"
            )
        self.config["output_format"] = value.lower()
        self.save_config()

    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value by key."""
        keys = key.split(".")
        value = self.config
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
                if value is None:
                    return default
            else:
                return default
        return value

    def set(self, key: str, value: Any):
        """Set configuration value by key."""
        keys = key.split(".")
        config = self.config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value
        self.save_config()


# Global configuration instance
_config_instance = None


def get_config() -> Config:
    """Get or create global configuration instance."""
    global _config_instance
    if _config_instance is None:
        _config_instance = Config()
    return _config_instance
