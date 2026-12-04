"""Configuration for notetool, read from environment variables."""

import os

NOTES_DIR = os.environ.get("NOTETOOL_DIR", "~/notes")
RETENTION_DAYS = int(os.environ.get("NOTETOOL_RETENTION_DAYS", "30"))
EDITOR = os.environ.get("NOTETOOL_EDITOR", "vi")
