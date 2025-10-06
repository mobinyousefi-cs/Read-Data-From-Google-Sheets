#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Google Sheets Viewer (Read Data From Google Sheets using Python)
File: config.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-06
Updated: 2025-10-06
License: MIT License (see LICENSE file for details)
=========================================================================================================

Description:
Configuration loader for credentials and runtime options.

Usage:
python -m gsheets_viewer --help

Notes:
- Set GOOGLE_SERVICE_ACCOUNT_JSON as an environment variable pointing to your
  service account credentials JSON file, OR pass --creds path.json at runtime.
"""

from __future__ import annotations
import os
from dataclasses import dataclass
from pathlib import Path
from .exceptions import ConfigError

DEFAULT_SCOPES = (
    "https://www.googleapis.com/auth/spreadsheets.readonly",
    "https://www.googleapis.com/auth/drive.readonly",
)

@dataclass(frozen=True)
class AppConfig:
    creds_path: Path
    scopes: tuple[str, ...] = DEFAULT_SCOPES

def resolve_config(creds_path: str | None = None) -> AppConfig:
    # Priority: CLI arg -> ENV -> common env var GOOGLE_APPLICATION_CREDENTIALS
    candidate = (
        Path(creds_path).expanduser()
        if creds_path
        else Path(os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON", "")).expanduser()
    )

    if not candidate or str(candidate) == "." or not candidate.exists():
        fallback = Path(os.getenv("GOOGLE_APPLICATION_CREDENTIALS", "")).expanduser()
        candidate = fallback

    if not candidate or str(candidate) == "." or not candidate.exists():
        raise ConfigError(
            "Service account credentials JSON not found. "
            "Provide via --creds /path/to/creds.json or set "
            "GOOGLE_SERVICE_ACCOUNT_JSON (or GOOGLE_APPLICATION_CREDENTIALS)."
        )
    return AppConfig(creds_path=candidate, scopes=DEFAULT_SCOPES)
