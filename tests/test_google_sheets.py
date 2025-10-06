#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Basic unit tests for the Google Sheets wrapper using fakes/mocks.
No external network calls are made.
"""

from types import SimpleNamespace
from gsheets_viewer.google_sheets import GSheetsClient
from gsheets_viewer.config import AppConfig

class FakeWorksheet:
    def __init__(self, rows):
        self._rows = rows
    def get_all_values(self):
        return self._rows

class FakeSpreadsheet:
    def __init__(self, rows):
        self._rows = rows
        self.sheet1 = FakeWorksheet(rows)
    def worksheet(self, name):
        return FakeWorksheet(self._rows)

class FakeGspreadClient:
    def __init__(self, rows):
        self._rows = rows
    def open(self, spreadsheet_name):
        return FakeSpreadsheet(self._rows)

def test_fetch_values_works(monkeypatch):
    rows = [["A", "B"], ["1", "2"], ["3", "4"]]
    fake_gc = FakeGspreadClient(rows)

    # Monkeypatch constructor to bypass auth
    monkeypatch.setattr(GSheetsClient, "__init__", lambda self, gc: setattr(self, "_gc", gc))
    client = GSheetsClient(fake_gc)

    out = client.fetch_values("Anything", "Sheet1")
    assert out == rows

def test_config_dataclass_defaults():
    cfg = AppConfig(creds_path=__file__)  # path exists
    assert "spreadsheets.readonly" in cfg.scopes[0]
