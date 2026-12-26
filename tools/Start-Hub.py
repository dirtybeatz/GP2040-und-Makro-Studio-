#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import argparse
import json
import os
import shutil
import subprocess
import sys
import threading
import urllib.request
import webbrowser
from pathlib import Path

DEFAULT_PORT = 8787


def get_bridge_health(port: int):
    url = f"http://127.0.0.1:{port}/bridge/health"
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(url, timeout=0.6) as resp:
            if resp.status == 200:
                data = json.loads(resp.read().decode("utf-8", errors="replace"))
                if data.get("ok"):
                    return data
    except Exception:
        return None
    return None


def find_chromium_browser():
    """Sucht Edge, Chrome oder Brave für den App-Modus (--app=URL ohne Adressleiste)."""
    candidates = ["msedge", "chrome", "brave", "chromium", "chromium-browser", "google-chrome"]
    for name in candidates:
        hit = shutil.which(name)
        if hit:
            return hit
    if os.name == "nt":
        roots = [
            os.environ.get("PROGRAMFILES(X86)", ""),
            os.environ.get("PROGRAMFILES", ""),
            os.environ.get("LOCALAPPDATA", ""),
        ]
        rel_paths = [
            r"Microsoft\Edge\Application\msedge.exe",
            r"Google\Chrome\Application\chrome.exe",
            r"BraveSoftware\Brave-Browser\Application\brave.exe",
        ]
        for root in roots:
            if not root:
                continue
            for rel in rel_paths:
                p = Path(root) / rel
                if p.is_file():
                    return str(p)
    return None


def open_hub(url: str, app_mode: bool = False) -> None:
    if app_mode:
        browser = find_chromium_browser()
        if browser:
            try:
                subprocess.Popen(
                    [browser, f"--app={url}"],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                return
            except Exception as e:
                print(f"[WARN] App-Modus fehlgeschlagen ({e}), nutze Standard-Browser.")
        else:
            print("[HINWEIS] Kein Chrome/Edge gefunden — öffne im Standard-Browser.")
    webbrowser.open(url)


def main() -> int:
    parser = argparse.ArgumentParser(description="Startet den GP2040-CE Tools Hub")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help=f"Port (Standard: {DEFAULT_PORT})")
    parser.add_argument("--tab", default="", help="Optionaler Start-Tab (z. B. macro, fleet, tools)")
    parser.add_argument("--app", action="store_true", help="Als eigenes App-Fenster ohne Adressleiste (Edge/Chrome) öffnen")
    parser.add_argument("--lan", action="store_true", help="Im lokalen Heimnetz mit 6-stelligem Einmal-PIN freigeben")
    parser.add_argument("--lan-readonly", action="store_true", help="LAN-Gäste im Nur-Lese-Modus starten")
    parser.add_argument("--mock", action="store_true", help="Gegen simulierten In-Memory GP2040-CE starten")
    args, extra = parser.parse_known_args()

    script_dir = Path(__file__).resolve().parent
    bridge = next(
        (p for p in (script_dir / "gp2040-bridge.py", script_dir.parent / "gp2040-bridge.py") if p.is_file()),
        None,
    )
    if bridge is None:
        print(f"[FEHLER] gp2040-bridge.py nicht gefunden in {script_dir}")
        return 1

    qs = f"?tab={args.tab}" if args.tab else ""
    hub_url = f"http://127.0.0.1:{args.port}/gp2040-hub.html{qs}"

    health = get_bridge_health(args.port)
    if health:
        if args.lan and not health.get("lan_mode"):
            print(f"[WARN] Auf Port {args.port} läuft bereits eine Bridge OHNE LAN-Freigabe.")
            print("       Bitte zuerst das laufende Bridge-Fenster schließen (Strg+C) und erneut starten.")
            return 1
        if args.mock and not health.get("mock_mode"):
            print(f"[WARN] Auf Port {args.port} läuft bereits eine Bridge OHNE Mock-Modus.")
            print("       Bitte zuerst das laufende Bridge-Fenster schließen (Strg+C) und erneut starten.")
            return 1
        print(f"[OK] Bridge läuft bereits auf Port {args.port}. Öffne {hub_url}")
        open_hub(hub_url, app_mode=args.app)
        return 0

    cmd = [sys.executable, str(bridge), "--port", str(args.port)]
    if args.lan:
        cmd.append("--lan")
    if args.lan_readonly:
        cmd.append("--lan-readonly")
    if args.mock:
        cmd.append("--mock")
    if args.app:
        threading.Timer(0.5, lambda: open_hub(hub_url, app_mode=True)).start()
    else:
        cmd.append("--open")
        if args.tab:
            cmd.extend(["--tab", args.tab])
    cmd.extend(extra)

    try:
        return subprocess.run(cmd, cwd=str(bridge.parent)).returncode
    except KeyboardInterrupt:
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
