#!/usr/bin/env python3
"""Startup script for Research Agent."""
import os, shutil, subprocess, sys
from pathlib import Path

def main():
    root = Path(__file__).parent
    env_path = root / "config" / ".env"
    example_path = root / "config" / ".env.example"
    if not env_path.exists() and example_path.exists():
        shutil.copy(example_path, env_path)
        print("[setup] Created config/.env from example.")
    for d in ("uploads", "cache"):
        (root / d).mkdir(exist_ok=True)
    cmd = [sys.executable, "-m", "uvicorn", "backend.main:app",
           "--host", os.getenv("APP_HOST", "0.0.0.0"),
           "--port", os.getenv("APP_PORT", "8000"), "--reload"]
    print("\n[run] Research Agent → http://localhost:8000")
    subprocess.run(cmd)

if __name__ == "__main__":
    main()
