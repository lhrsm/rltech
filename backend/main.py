"""Entrada da API para a Vercel (vercel.json: root backend/, entrypoint main:app) e para uvicorn main:app."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.main import app  # noqa: E402,F401
