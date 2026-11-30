"""Launcher script for ScholarPilot Web UI & API server."""

from __future__ import annotations

import argparse
import sys
import threading
import time
import webbrowser
from pathlib import Path

import uvicorn

ROOT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT_DIR))


def ensure_workspace_dirs() -> None:
    """Ensure library/, notes/, logs/ directories exist before server start."""
    for dirname in ["library", "notes", "logs"]:
        (ROOT_DIR / dirname).mkdir(parents=True, exist_ok=True)


def open_browser_after_delay(url: str, delay_sec: float = 1.2) -> None:
    """Open default web browser after server starts."""
    def _open() -> None:
        time.sleep(delay_sec)
        try:
            webbrowser.open(url)
        except Exception:
            pass

    t = threading.Thread(target=_open, daemon=True)
    t.start()


def main() -> None:
    parser = argparse.ArgumentParser(description="ScholarPilot Web Dashboard & API Server")
    parser.add_argument(
        "--host",
        type=str,
        default="127.0.0.1",
        help="Bind socket host (default: 127.0.0.1)",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8000,
        help="Bind socket port (default: 8000)",
    )
    parser.add_argument(
        "--reload",
        action="store_true",
        default=False,
        help="Enable auto-reload on code change",
    )
    parser.add_argument(
        "--no-browser",
        action="store_true",
        default=False,
        help="Do not automatically launch web browser",
    )
    args = parser.parse_args()

    ensure_workspace_dirs()
    url = f"http://{args.host}:{args.port}"

    print("=" * 65)
    print("  ScholarPilot Autonomous Research & Study Agent — Web UI")
    print(f"  URL: {url}")
    print(f"  API Documentation: {url}/docs")
    print("  AI-Safety-First Architecture with Active Kill Switch & Guard")
    print("=" * 65)

    if not args.no_browser and not args.reload:
        open_browser_after_delay(url)

    uvicorn.run(
        "src.server:app",
        host=args.host,
        port=args.port,
        reload=args.reload,
        log_level="info",
    )


if __name__ == "__main__":
    main()
