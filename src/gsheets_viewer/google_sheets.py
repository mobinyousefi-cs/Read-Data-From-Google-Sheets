#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Google Sheets Viewer (Read Data From Google Sheets using Python)
File: google_sheets.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-06
Updated: 2025-10-06
License: MIT License (see LICENSE file for details)
=========================================================================================================

Description:
Thin wrapper around gspread using a Service Account to read Google Sheets.

Usage:
from gsheets_viewer.google_sheets import GSheetsClient
client = GSheetsClient.from_service_account("creds.json")
rows = client.fetch_values("MySheetName", "Sheet1")
"""

from __future__ import annotations
from typing import List
import gspread
from oauth2client.service_account import ServiceAccountCredentials  # per spec
from .exceptions import GoogleSheetsError
from .config import AppConfig

class GSheetsClient:
    def __init__(self, gc: gspread.Client):
        self._gc = gc

    @classmethod
    def from_config(cls, config: AppConfig) -> "GSheetsClient":
        try:
            credentials = ServiceAccountCredentials.from_json_keyfile_name(
                filename=str(config.creds_path),
                scopes=list(config.scopes),
            )
            gc = gspread.authorize(credentials)
            return cls(gc)
        except Exception as exc:  # broad by design to surface Google auth errors
            raise GoogleSheetsError(f"Failed to authorize gspread: {exc}") from exc

    def fetch_values(self, spreadsheet_name: str, worksheet_name: str | None = None) -> List[List[str]]:
        try:
            sh = self._gc.open(spreadsheet_name)  # requires the sheet is shared with the SA email
        except Exception as exc:
            raise GoogleSheetsError(f"Unable to open spreadsheet '{spreadsheet_name}': {exc}") from exc

        try:
            ws = sh.worksheet(worksheet_name) if worksheet_name else sh.sheet1
            values = ws.get_all_values()
            return values or []
        except Exception as exc:
            raise GoogleSheetsError(
                f"Unable to read worksheet '{worksheet_name or 'sheet1'}' from '{spreadsheet_name}': {exc}"
            ) from exc
