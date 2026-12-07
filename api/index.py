# Vercel serverless entrypoint for the Flask app.
# Vercel's Python runtime serves api/index.py; all routes rewrite to it (see vercel.json).
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app import app  # noqa: E402  (Flask app instance)

# Vercel looks for `app` in this module.
__all__ = ["app"]
