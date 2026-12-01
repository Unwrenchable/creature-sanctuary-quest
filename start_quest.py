#!/usr/bin/env python3
"""One command to begin: opens the browser Quest Hub.

Usage:
  python start_quest.py

Teachers can double-click start_quest.bat on Windows.
Students learn in the browser first; the Terminal Dojo teaches real commands later.
"""
from __future__ import annotations

import threading
import time
import webbrowser

from quest_hub.app import app


def _open_browser() -> None:
    time.sleep(0.8)
    webbrowser.open("http://127.0.0.1:5000")


def main() -> None:
    print("=" * 56)
    print("  Creature Sanctuary Quest — Browser Hub")
    print("  Opened at http://127.0.0.1:5000")
    print("  Learn in the browser → earn the terminal.")
    print("  Press Ctrl+C to stop.")
    print("=" * 56)
    threading.Thread(target=_open_browser, daemon=True).start()
    app.run(host="0.0.0.0", port=5000, debug=False)


if __name__ == "__main__":
    main()
