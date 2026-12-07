import os
import sys
from pathlib import Path

# Settings are loaded at import time, so provide a valid secret before importing the app.
os.environ.setdefault("JWT_SECRET_KEY", "test-secret-key-that-is-long-enough-for-hs256")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
