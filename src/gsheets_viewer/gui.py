#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Google Sheets Viewer (Read Data From Google Sheets using Python)
File: gui.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-06
Updated: 2025-10-06
License: MIT License (see LICENSE file for details)
=========================================================================================================

Description:
Tkinter-based GUI that lets the user enter Spreadsheet and Worksheet names,
fetch data via gspread, and display it in a Treeview grid.
"""

from __future__ import annotations
import tkinter as tk
from tkinter import ttk, messagebox
from typing import List

from .google_sheets import GSheetsClient
from .config import resolve_config
from .exceptions import ConfigError, GoogleSheetsError

class App(tk.Tk):
    def __init__(self, creds_path: str | None = None):
        super().__init__()
        self.title("Google Sheets Viewer")
        self.geometry("980x600")
        self.minsize(800, 500)

        # Top form frame
        frm = ttk.Frame(self, padding=12)
        frm.pack(side=tk.TOP, fill=tk.X)

        ttk.Label(frm, text="Spreadsheet Name:").grid(row=0, column=0, sticky="w")
        self.var_spreadsheet = tk.StringVar()
        ent_spreadsheet = ttk.Entry(frm, textvariable=self.var_spreadsheet, width=40)
        ent_spreadsheet.grid(row=0, column=1, padx=6, pady=4, sticky="we")

        ttk.Label(frm, text="Worksheet Name (optional):").grid(row=0, column=2, sticky="w")
        self.var_worksheet = tk.StringVar()
        ent_worksheet = ttk.Entry(frm, textvariable=self.var_worksheet, width=30)
        ent_worksheet.grid(row=0, column=3, padx=6, pady=4, sticky="we")

        self.btn_fetch = ttk.Button(frm, text="Fetch", command=self.on_fetch)
        self.btn_fetch.grid(row=0, column=4, padx=6)

        frm.grid_columnconfigure(1, weight=2)
        frm.grid_columnconfigure(3, weight=1)

        # Treeview for data
        self.tree = ttk.Treeview(self, show="headings")
        vsb = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(self, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        self.tree.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=12, pady=(6,0))
        vsb.pack(side=tk.RIGHT, fill=tk.Y)
        hsb.pack(side=tk.BOTTOM, fill=tk.X)

        self._creds_path_cli = creds_path

    def _configure_columns(self, rows: List[List[str]]) -> None:
        self.tree.delete(*self.tree.get_children())
        for col in self.tree["columns"]:
            self.tree.heading(col, text="")
        self.tree["columns"] = []

        if not rows:
            return

        # Use first row for headers if non-empty, otherwise generate generic headers
        headers = rows[0] if any(rows[0]) else [f"Col {i+1}" for i in range(len(rows[0]))]
        self.tree["columns"] = list(range(len(headers)))
        for idx, h in enumerate(headers):
            self.tree.heading(idx, text=h or f"Col {idx+1}")
            self.tree.column(idx, width=120, stretch=True)

        data_rows = rows[1:] if any(rows[0]) else rows
        for r in data_rows:
            # Pad or trim to match column count
            if len(r) < len(headers):
                r = r + [""] * (len(headers) - len(r))
            elif len(r) > len(headers):
                r = r[: len(headers)]
            self.tree.insert("", tk.END, values=r)

    def on_fetch(self) -> None:
        spreadsheet = self.var_spreadsheet.get().strip()
        worksheet = self.var_worksheet.get().strip() or None

        if not spreadsheet:
            messagebox.showwarning("Input Required", "Please enter a Spreadsheet Name.")
            return

        self.btn_fetch.configure(state=tk.DISABLED)
        try:
            config = resolve_config(self._creds_path_cli)
            client = GSheetsClient.from_config(config)
            rows = client.fetch_values(spreadsheet, worksheet)
            self._configure_columns(rows)
            if not rows:
                messagebox.showinfo("No Data", "The sheet is empty or could not retrieve data.")
        except (ConfigError, GoogleSheetsError) as exc:
            messagebox.showerror("Error", str(exc))
        except Exception as unexpected:
            messagebox.showerror("Unexpected Error", str(unexpected))
        finally:
            self.btn_fetch.configure(state=tk.NORMAL)

def run_gui(creds_path: str | None = None) -> None:
    app = App(creds_path=creds_path)
    app.mainloop()
