"""Shared test fixtures."""

import sqlite3

import pytest


@pytest.fixture(autouse=True)
def _close_sqlite_connections(monkeypatch):
    """Close every sqlite connection a test opens.

    The search index keeps one connection for the lifetime of the MCP server,
    so tests can't close it through the public API; tracking connects here
    keeps the suite free of ResourceWarnings (and lets warnings stay errors).
    """
    opened: list[sqlite3.Connection] = []
    real_connect = sqlite3.connect

    def tracking_connect(*args, **kwargs):
        conn = real_connect(*args, **kwargs)
        opened.append(conn)
        return conn

    monkeypatch.setattr(sqlite3, "connect", tracking_connect)
    yield
    for conn in opened:
        conn.close()
