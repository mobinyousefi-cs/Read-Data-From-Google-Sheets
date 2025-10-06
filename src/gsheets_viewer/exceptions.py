#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Google Sheets Viewer (Read Data From Google Sheets using Python)
File: exceptions.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-06
Updated: 2025-10-06
License: MIT License (see LICENSE file for details)
=========================================================================================================

Description:
Custom exception types for the application.
"""

class ConfigError(RuntimeError):
    """Raised when configuration or credentials are invalid/missing."""

class GoogleSheetsError(RuntimeError):
    """Raised for Google Sheets access/operation errors."""
