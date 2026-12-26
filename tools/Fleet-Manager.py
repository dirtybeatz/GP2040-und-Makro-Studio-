#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import argparse
import json
import subprocess
import sys
import threading
import urllib.request
import webbrowser
from pathlib import Path

DEFAULT_PORT = 8787
LEGACY_PORT = 8765


def is_bridge_running(port: int) -> bool:
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(f"http://127.0.0.1:{port}/bridge/health", timeout=0.6) as resp:
            return resp.status == 200 and bool(json.loads(resp.read().decode("utf-8", errors="replace")).get("ok"))
    except Exception:
        return False


def main() -> int:
    parser = argparse.ArgumentParser(description="Öffnet den GP2040-CE Fleet-Manager im Hub")
    parser.add_argument("--port", type=int, default=None, help=f"Port (Standard: {DEFAULT_PORT})")
    parser.add_argument("--standalone", action="store_true", help="Direkt fleet-manager.html statt Hub-Tab öffnen")
    parser.add_argument("--legacy", action="store_true", help="Alte tools/fleet-bridge.py auf Port 8765 starten")
    args, extra = parser.parse_known_args()

    script_dir = Path(__file__).resolve().parent

    if args.legacy:
        legacy = script_dir / "fleet-bridge.py"
        if not legacy.is_file():
            print(f"[FEHLER] Legacy-Bridge nicht gefunden: {legacy}")
            return 1
        port = args.port if args.port is not None else LEGACY_PORT
        print(f"[START] Legacy fleet-bridge.py -> http://127.0.0.1:{port}")
        threading.Timer(0.8, lambda: webbrowser.open(f"http://127.0.0.1:{port}")).start()
        try:
            return subprocess.run([sys.executable, str(legacy), "--port", str(port), *extra], cwd=str(script_dir)).returncode
        except KeyboardInterrupt:
            return 0

    port = args.port if args.port is not None else DEFAULT_PORT
    bridge = next(
        (p for p in (script_dir / "gp2040-bridge.py", script_dir.parent / "gp2040-bridge.py") if p.is_file()),
        None,
    )
    if bridge is None:
        print(f"[FEHLER] gp2040-bridge.py nicht gefunden in {script_dir} oder {script_dir.parent}")
        return 1

    target_url = (
        f"http://127.0.0.1:{port}/fleet-manager.html"
        if args.standalone
        else f"http://127.0.0.1:{port}/gp2040-hub.html?tab=fleet"
    )

    if is_bridge_running(port):
        print(f"[OK] Bridge läuft bereits auf Port {port}. Öffne {target_url}")
        webbrowser.open(target_url)
        return 0

    cmd = [sys.executable, str(bridge), "--port", str(port)]
    if not args.standalone:
        cmd.extend(["--open", "--tab", "fleet"])
    else:
        threading.Timer(0.5, lambda: webbrowser.open(target_url)).start()
    cmd.extend(extra)

    try:
        return subprocess.run(cmd, cwd=str(bridge.parent)).returncode
    except KeyboardInterrupt:
        print("\n[STOP] Fleet-Manager beendet.")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
