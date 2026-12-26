#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kompatibilitäts-Wrapper: leitet auf die einheitliche gp2040-bridge.py (Port 8787) weiter."""
import subprocess
import sys
from pathlib import Path


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    bridge = next(
        (p for p in (script_dir / "gp2040-bridge.py", script_dir.parent / "gp2040-bridge.py") if p.is_file()),
        None,
    )
    if bridge is None:
        print("[FEHLER] gp2040-bridge.py nicht gefunden.")
        return 1

    print("[HINWEIS] cors_proxy.py ist jetzt in gp2040-bridge.py integriert (Standard-Port 8787).")
    print("          Tipp: Für Port 8765 einfach '--port 8765' anhängen.\n")
    try:
        return subprocess.run([sys.executable, str(bridge), *sys.argv[1:]], cwd=str(bridge.parent)).returncode
    except KeyboardInterrupt:
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
