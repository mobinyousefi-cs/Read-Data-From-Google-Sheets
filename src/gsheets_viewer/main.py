#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Google Sheets Viewer (Read Data From Google Sheets using Python)
File: main.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-06
Updated: 2025-10-06
License: MIT License (see LICENSE file for details)
=========================================================================================================

Description:
CLI entry points and programmatic API surface.

Usage:
python -m gsheets_viewer --help
gsheets-viewer --creds /path/to/service_account.json
"""

from __future__ import annotations
import argparse
from .gui import run_gui

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="gsheets-viewer",
        description="Read data from Google Sheets and display in a Tkinter GUI.",
    )
    p.add_argument(
        "--creds",
        type=str,
        default=None,
        help="Path to Google Service Account JSON. "
             "Alternatively set GOOGLE_SERVICE_ACCOUNT_JSON or GOOGLE_APPLICATION_CREDENTIALS."
    )
    return p

def main() -> None:
    args = build_parser().parse_args()
    run_gui(creds_path=args.creds)

if __name__ == "__main__":
    main()
