#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import argparse
import copy
import datetime as dt
import functools
import html
import ipaddress
import json
import os
import re
import secrets
import shutil
import socket
import struct
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
import webbrowser
from http.cookies import SimpleCookie
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST = "127.0.0.1"
API_LOCK = threading.Lock()
JOBS_LOCK = threading.Lock()
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))  # System-Proxy umgehen

# Kurzer Cache für /api/getFirmwareVersion, damit Hub + Fleet-Manager lwIP nicht doppelt pingen
STATUS_CACHE = {"ts": 0.0, "reachable": False, "device": None, "error": None}
STATUS_CACHE_TTL = 1.5


AUTH_LOCK = threading.Lock()
SESSION_COOKIE_NAME = "gp2040_session"
SESSION_TTL_SEC = 12 * 3600
MAX_SESSIONS = 16
MAX_PIN_FAILS = 5
PIN_LOCKOUT_SEC = 60

LAN_STATE = {
    "enabled": False,
    "readonly": False,
    "allow_tools": False,
    "reusable_pin": False,
    "pin": None,
    "sessions": {},  # token -> {"id", "ip", "ua", "device", "created_at", "last_seen", "created_wall", "last_seen_wall"}
    "fails": {},     # ip -> {"count", "locked_until"}
    "lan_ips": [],
}

MOCK_LOCK = threading.Lock()
MOCK_STATE = {
    "enabled": False,
    "board": "FlatboxRev4",
    "slots": 10,
    "store": {},
    "reboots": 0,
}

LOGIN_PAGE_HTML = """<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="color-scheme" content="dark">
  <title>GP2040-CE Hub — LAN-Anmeldung</title>
  <link rel="icon" type="image/svg+xml" href="/icons/icon.svg">
  <style>
    *, *::before, *::after { box-sizing: border-box; }
    body {
      margin: 0; min-height: 100vh; display: grid; place-items: center; padding: 18px;
      background: #0d1017; color: #e6ebf5;
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
    }
    .card {
      width: 100%; max-width: 380px; background: #151a24;
      border: 1px solid #283246; border-radius: 14px; padding: 24px 22px;
      box-shadow: 0 14px 36px rgba(0, 0, 0, 0.48);
    }
    .brand { display: flex; align-items: center; gap: 10px; margin-bottom: 14px; }
    .mark {
      width: 34px; height: 34px; border-radius: 8px;
      background: rgba(79, 140, 255, 0.16); border: 1px solid #4f8cff;
      color: #4f8cff; display: grid; place-items: center; flex-shrink: 0;
    }
    h1 { margin: 0; font-size: 17px; }
    .sub { margin: 0 0 18px; font-size: 13px; color: #93a0b8; line-height: 1.45; }
    label { display: block; font-size: 12px; font-weight: 600; color: #93a0b8; margin-bottom: 6px; }
    input {
      width: 100%; height: 48px; padding: 0 14px; border-radius: 8px;
      background: #0d1017; border: 1px solid #374561; color: #e6ebf5;
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 24px; letter-spacing: 0.28em; text-align: center;
      outline: none;
    }
    input:focus { border-color: #4f8cff; box-shadow: 0 0 0 3px rgba(79, 140, 255, 0.2); }
    button {
      margin-top: 14px; width: 100%; height: 44px; border-radius: 8px; border: none;
      background: #4f8cff; color: #fff; font-size: 14.5px; font-weight: 650; cursor: pointer;
    }
    button:hover:not(:disabled) { filter: brightness(1.08); }
    button:disabled { opacity: 0.5; cursor: not-allowed; }
    .msg {
      margin-top: 12px; padding: 9px 11px; border-radius: 7px; font-size: 12.5px;
      display: none; line-height: 1.4;
    }
    .msg.err { display: block; background: rgba(255, 92, 108, 0.16); border: 1px solid rgba(255, 92, 108, 0.45); color: #fecaca; }
    .msg.ok { display: block; background: rgba(46, 204, 113, 0.15); border: 1px solid rgba(46, 204, 113, 0.4); color: #a7f3d0; }
    .hint { margin: 16px 0 0; font-size: 11.5px; color: #6c7890; text-align: center; }
  </style>
</head>
<body>
  <main class="card">
    <div class="brand">
      <span class="mark" aria-hidden="true">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
          <rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>
        </svg>
      </span>
      <h1>GP2040-CE Hub · LAN</h1>
    </div>
    <p class="sub">Gib den 6-stelligen Einmal-PIN aus der PC-Konsole (oder dem Hub-LAN-Fenster) ein, um dieses Gerät anzumelden.</p>
    <form id="loginForm" autocomplete="off">
      <label for="pin">6-stelliger Einmal-PIN</label>
      <input id="pin" name="pin" type="text" inputmode="numeric" pattern="[0-9 ]*" maxlength="9"
             autocomplete="one-time-code" placeholder="000 000" autofocus required>
      <button type="submit" id="btnSubmit">Entsperren</button>
    </form>
    <div id="msg" class="msg" role="alert"></div>
    <p class="hint">Sitzung gilt nur im lokalen Heimnetz (HttpOnly-Cookie, 12 Std.).</p>
  </main>
  <script>
    const NEXT_URL = __NEXT_JSON__;
    const form = document.getElementById('loginForm');
    const pinEl = document.getElementById('pin');
    const btn = document.getElementById('btnSubmit');
    const msg = document.getElementById('msg');

    function show(text, cls) { msg.textContent = text; msg.className = 'msg ' + cls; }

    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const digits = pinEl.value.replace(/\\D+/g, '');
      if (digits.length !== 6) { show('Bitte genau 6 Ziffern eingeben.', 'err'); pinEl.focus(); return; }
      btn.disabled = true;
      btn.textContent = 'Prüfe…';
      msg.className = 'msg';
      try {
        const r = await fetch('/bridge/auth/login', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ pin: digits })
        });
        const d = await r.json().catch(() => ({}));
        if (r.ok && d.ok) {
          show('Angemeldet — öffne Hub…', 'ok');
          window.location.replace(NEXT_URL);
          return;
        }
        show(d.error || ('Anmeldung fehlgeschlagen (HTTP ' + r.status + ').'), 'err');
        pinEl.select();
        pinEl.focus();
      } catch (err) {
        show('Bridge nicht erreichbar: ' + err.message, 'err');
      } finally {
        btn.disabled = false;
        btn.textContent = 'Entsperren';
      }
    });
  </script>
</body>
</html>
"""


def _generate_pin() -> str:
    return f"{secrets.randbelow(1_000_000):06d}"


def _format_pin(pin: str) -> str:
    if pin and len(pin) == 6:
        return f"{pin[:3]} {pin[3:]}"
    return str(pin or "")


def _get_lan_ips() -> list:
    found = []
    # Primäre Route-IP ermitteln (sendet kein Paket über das Netzwerk)
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("10.255.255.255", 1))
            ip = s.getsockname()[0]
            if ip and not ip.startswith(("127.", "169.254.")):
                found.append(ip)
    except OSError:
        pass
    # Fallback über Hostname
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ip = info[4][0]
            if ip and not ip.startswith(("127.", "169.254.")) and ip not in found:
                found.append(ip)
    except OSError:
        pass
    return found


def _is_loopback_ip(ip_str: str) -> bool:
    if not ip_str:
        return False
    clean = ip_str.split("%", 1)[0].strip()
    if clean.startswith("::ffff:"):
        clean = clean[7:]
    try:
        return ipaddress.ip_address(clean).is_loopback
    except ValueError:
        return False


def _is_private_client_ip(ip_str: str) -> bool:
    if not ip_str:
        return False
    clean = ip_str.split("%", 1)[0].strip()
    if clean.startswith("::ffff:"):
        clean = clean[7:]
    try:
        addr = ipaddress.ip_address(clean)
        return addr.is_loopback or addr.is_private or addr.is_link_local
    except ValueError:
        return False


def _sanitize_next_path(raw: str) -> str:
    val = str(raw or "").strip()
    if not val or not val.startswith("/") or val.startswith("//") or "\r" in val or "\n" in val or "\\" in val:
        return "/gp2040-hub.html"
    if val.startswith("/bridge/login"):
        return "/gp2040-hub.html"
    return val


def _prune_sessions(now: float) -> None:
    expired = [t for t, s in LAN_STATE["sessions"].items() if (now - s["last_seen"]) > SESSION_TTL_SEC]
    for t in expired:
        LAN_STATE["sessions"].pop(t, None)
    if len(LAN_STATE["sessions"]) > MAX_SESSIONS:
        ordered = sorted(LAN_STATE["sessions"].items(), key=lambda kv: kv[1]["last_seen"])
        for t, _ in ordered[:-MAX_SESSIONS]:
            LAN_STATE["sessions"].pop(t, None)


JOBS = {}  # job_id -> dict


def _is_within(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False


def _resolve_script(base_dir: Path, *candidates: str):
    for rel in candidates:
        p = (base_dir / rel).resolve()
        if p.is_file() and _is_within(p, base_dir):
            return p
    return None


def _discover_uf2_files(base_dir: Path):
    """Findet lokale .uf2-Dateien innerhalb von base_dir (ohne Path-Traversal)."""
    nuke = _resolve_script(base_dir, "tools/flash_nuke.uf2", "flash_nuke.uf2", "downloads/flash_nuke.uf2")
    nuke_rel = nuke.relative_to(base_dir).as_posix() if nuke else None

    seen = set()
    found = []
    search_dirs = [base_dir / "downloads", base_dir / "firmware", base_dir / "tools", base_dir]
    for sdir in search_dirs:
        if not sdir.is_dir():
            continue
        try:
            entries = sorted(sdir.iterdir(), key=lambda p: p.stat().st_mtime, reverse=True)
        except OSError:
            continue
        for p in entries:
            if not p.is_file() or p.suffix.lower() != ".uf2":
                continue
            rp = p.resolve()
            if not _is_within(rp, base_dir):
                continue
            rel = rp.relative_to(base_dir).as_posix()
            if rel in seen:
                continue
            seen.add(rel)
            if p.name.lower() == "flash_nuke.uf2":
                continue
            try:
                size_kb = round(p.stat().st_size / 1024, 1)
            except OSError:
                size_kb = 0.0
            found.append({"path": rel, "name": p.name, "size_kb": size_kb})
    return found, nuke, nuke_rel


def _get_tool_definitions(base_dir: Path):
    ps1 = _resolve_script(base_dir, "tools/auto-flash.ps1", "auto-flash.ps1")
    return {
        "flash-flatbox": {
            "id": "flash-flatbox",
            "label": "Flash Flatbox Ultra (FlatboxRev4)",
            "kind": "flash",
            "script": _resolve_script(base_dir, "tools/Flash-Flatbox.py", "Flash-Flatbox.py"),
            "requires_ps1": True,
            "ps1": ps1,
            "default_console": True,
        },
        "flash-haute42": {
            "id": "flash-haute42",
            "label": "Flash Haute42 S16 (Haute42COSMOX)",
            "kind": "flash",
            "script": _resolve_script(base_dir, "tools/Flash-Haute42.py", "Flash-Haute42.py"),
            "requires_ps1": True,
            "ps1": ps1,
            "default_console": True,
        },
        "flash-pico2w": {
            "id": "flash-pico2w",
            "label": "Flash Pi Pico 2 W (Pico2W)",
            "kind": "flash",
            "script": _resolve_script(base_dir, "tools/FlashPico2W.py", "FlashPico2W.py"),
            "requires_ps1": True,
            "ps1": ps1,
            "default_console": True,
        },
        "backup-repo": {
            "id": "backup-repo",
            "label": "Repo-Backup (ZIP)",
            "kind": "backup",
            "script": _resolve_script(base_dir, "Backup-GP2040-Repo.py", "tools/Backup-GP2040-Repo.py"),
            "requires_ps1": False,
            "ps1": None,
            "default_console": False,
        },
    }


GH_AUTH_CACHE = {"ts": 0.0, "ok": False}


def _is_safe_local_target(raw_url: str) -> bool:
    """Erlaubt nur http(s):// zu localhost, privaten LAN-IPs oder *.local (SSRF-Schutz)."""
    try:
        parsed = urllib.parse.urlsplit(raw_url)
    except Exception:
        return False
    if parsed.scheme not in ("http", "https"):
        return False
    host = (parsed.hostname or "").strip().lower()
    if not host:
        return False
    if host in ("localhost", "127.0.0.1", "::1") or host.endswith(".local"):
        return True
    try:
        ip = ipaddress.ip_address(host)
        return ip.is_private or ip.is_loopback or ip.is_link_local
    except ValueError:
        return False


def _check_gh_auth() -> bool:
    if not shutil.which("gh"):
        return False
    now = time.monotonic()
    if (now - GH_AUTH_CACHE["ts"]) < 30.0:
        return GH_AUTH_CACHE["ok"]
    try:
        res = subprocess.run(["gh", "auth", "status"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=2.5)
        ok = (res.returncode == 0)
    except Exception:
        ok = False
    GH_AUTH_CACHE.update({"ts": time.monotonic(), "ok": ok})
    return ok


def _parse_user_agent(ua: str) -> str:
    s = str(ua or "")
    browser = "Browser"
    if "Edg/" in s or "Edge/" in s:
        browser = "Edge"
    elif "OPR/" in s or "Opera" in s:
        browser = "Opera"
    elif "Firefox/" in s or "FxiOS/" in s:
        browser = "Firefox"
    elif "Brave" in s:
        browser = "Brave"
    elif "Chrome/" in s or "CriOS/" in s:
        browser = "Chrome"
    elif "Safari/" in s:
        browser = "Safari"
    elif "curl/" in s.lower():
        browser = "curl"
    elif "Python" in s:
        browser = "Python"

    os_name = ""
    if "iPhone" in s:
        os_name = "iPhone"
    elif "iPad" in s:
        os_name = "iPad"
    elif "Android" in s:
        os_name = "Android"
    elif "Windows" in s:
        os_name = "Windows"
    elif "Mac OS X" in s or "Macintosh" in s:
        os_name = "macOS"
    elif "Linux" in s:
        os_name = "Linux"

    return f"{browser} · {os_name}" if os_name else browser


def _build_mock_splash() -> list:
    """Erzeugt ein kleines 128x64-SSD1306-Testbild (Rahmen + Streifen)."""
    buf = [0] * 1024
    for x in range(128):
        buf[x] |= 0x01           # obere Kante
        buf[7 * 128 + x] |= 0x80 # untere Kante
    for p in range(8):
        buf[p * 128] |= 0xFF
        buf[p * 128 + 127] |= 0xFF
    for x in range(28, 100):
        if (x // 6) % 2 == 0:
            buf[3 * 128 + x] |= 0x3C
            buf[4 * 128 + x] |= 0x3C
    return buf


def _init_mock_store(board: str = "FlatboxRev4", slots: int = 10) -> None:
    slots = max(6, min(24, int(slots)))
    board_clean = re.sub(r"[^A-Za-z0-9_-]", "", str(board or "FlatboxRev4"))[:32] or "FlatboxRev4"
    is_2350 = board_clean.lower() == "pico2w"
    labels = {
        "FlatboxRev4": "Flatbox Ultra (Mock)",
        "Haute42COSMOX": "Haute42 S16 (Mock)",
        "Pico": "Raspberry Pi Pico (Mock)",
        "Pico2W": "Pi Pico 2 W (Mock)",
    }
    pins = {f"pin{g:02d}": 0 for g in range(30)}
    pins.update({
        "pin00": -10, "pin01": -10,
        "pin02": 1, "pin03": 2, "pin04": 3, "pin05": 4,
        "pin06": 5, "pin07": 6, "pin08": -10, "pin09": 12, "pin10": 11,
        "pin11": 7, "pin12": 8, "pin13": 10, "pin14": 9, "pin15": -10,
        "pin16": 13, "pin17": 14, "pin18": 15, "pin19": 16, "pin20": 17, "pin21": 18,
    })
    if not is_2350:
        pins.update({"pin28": -10, "pin29": -10})

    macro_list = []
    for i in range(slots):
        macro_list.append({
            "enabled": i < 2,
            "exclusive": True,
            "interruptible": i != 0,
            "showFrames": True,
            "macroType": 1,
            "useMacroTriggerButton": True,
            "macroTriggerPin": -1,
            "macroTriggerButton": 32 if i == 0 else (16 if i == 1 else 0),
            "macroLabel": f"Mock Combo {i + 1}" if i < 2 else "",
            "macroInputs": (
                [
                    {"buttonMask": 131072, "duration": 33332, "waitDuration": 0},
                    {"buttonMask": 655360, "duration": 33332, "waitDuration": 0},
                    {"buttonMask": 524292, "duration": 49998, "waitDuration": 33332},
                ]
                if i < 2 else []
            ),
        })

    btn_keys = ["Up", "Down", "Left", "Right", "B1", "B2", "B3", "B4", "L1", "R1", "L2", "R2", "S1", "S2", "L3", "R3", "A1", "A2"]
    theme = {"enabled": True}
    for k in btn_keys:
        theme[k] = {"u": 0x0F766E, "d": 0x2DD4BF} if k in ("Up", "Down", "Left", "Right") else {"u": 0x1E3A8A, "d": 0x38BDF8}

    store = {
        "firmware": {
            "boardConfig": board_clean,
            "boardConfigLabel": labels.get(board_clean, f"{board_clean} (Mock)"),
            "boardConfigFileName": board_clean,
            "version": f"v0.7.11-mock-{slots}m",
            "mock": True,
        },
        "memory": {
            "totalFlash": 4194304 if is_2350 else 2097152,
            "usedFlash": 712704 if is_2350 else 642048,
            "staticAllocs": 48200 if is_2350 else 41200,
            "totalHeap": 524288 if is_2350 else 204800,
            "usedHeap": 96400,
            "eepromBudget": 65536 if is_2350 else 32768,
        },
        "gamepad": {
            "inputMode": 4, "dpadMode": 0, "socdMode": 1,
            "invertXAxis": False, "invertYAxis": False,
            "switchTpShareForDs4": True, "lockHotkeys": False,
            "fourWayMode": False, "profileNumber": 1,
            "debounceDelay": 5, "inputModeAuthType": 2, "controllerType": 7,
            "hotkey01": {"auxMask": 0, "buttonsMask": 768, "dpadMask": 2, "action": 1},
            "hotkey02": {"auxMask": 0, "buttonsMask": 768, "dpadMask": 4, "action": 2},
            "hotkey03": {"auxMask": 0, "buttonsMask": 768, "dpadMask": 8, "action": 3},
            "hotkey04": {"auxMask": 0, "buttonsMask": 768, "dpadMask": 1, "action": 4},
        },
        "pins": pins,
        "profiles": {
            "alternativePinMappings": [
                {**pins, "pin19": 0, "profileLabel": "FPS (ohne R3)", "enabled": True},
                {**pins, "pin04": 4, "pin05": 3, "profileLabel": "P2 Mirror", "enabled": False},
                {**{f"pin{g:02d}": 0 for g in range(30)}, "profileLabel": "Profil 4", "enabled": False},
            ]
        },
        "keyboard": {
            "Up": 26, "Down": 22, "Left": 4, "Right": 7,
            "B1": 29, "B2": 27, "B3": 6, "B4": 25,
            "L1": 20, "R1": 8, "L2": 21, "R2": 23,
            "S1": 43, "S2": 40, "L3": 0, "R3": 0, "A1": 41, "A2": 0,
        },
        "display": {
            "enabled": True, "flipDisplay": 0, "invertDisplay": False,
            "buttonLayout": 1, "buttonLayoutRight": 1,
            "splashMode": 0, "splashChoice": 0, "splashDuration": 3000,
            "displaySaverTimeout": 0, "turnOffWhenSuspended": False,
            "inputMode": True, "turboMode": True, "dpadMode": True,
            "socdMode": True, "macroMode": True, "profileMode": True,
        },
        "leds": {
            "dataPin": 26 if board_clean == "Haute42COSMOX" else 15,
            "ledFormat": 0, "ledLayout": 1, "ledsPerButton": 1,
            "brightnessMaximum": 112, "brightnessSteps": 5,
            "turnOffWhenSuspended": False, "pledType": 1, "pledColor": 65280,
            **{f"index{k}": i if i < 12 else -1 for i, k in enumerate(btn_keys)},
        },
        "theme": theme,
        "peripherals": {
            "peripheral": {
                "i2c0": {"enabled": True, "sda": 0, "scl": 1, "speed": 400000},
                "i2c1": {"enabled": False, "sda": -1, "scl": -1, "speed": 400000},
                "spi0": {"enabled": False, "rx": -1, "cs": -1, "sck": -1, "tx": -1},
                "spi1": {"enabled": False, "rx": -1, "cs": -1, "sck": -1, "tx": -1},
                "usb0": {"enabled": not is_2350, "dp": -1 if is_2350 else 28, "enable5v": False, "order": 0},
            }
        },
        "addons": {
            "TurboInputEnabled": 1, "turboShotCount": 15,
            "DualDirectionalInputEnabled": 1, "ddiDpadMode": 0, "ddiCombineMode": 0,
            "BootselButtonAddonEnabled": 1, "BuzzerSpeakerAddonEnabled": 0,
            "PS4ModeAddonEnabled": 1, "PS5ModeAddonEnabled": 0,
            "ReverseInputEnabled": 0, "FocusModeAddonEnabled": 0,
            "WiiExtensionAddonEnabled": 0, "SNESpadAddonEnabled": 0,
            "RotaryEncoderAddonEnabled": 0, "ReactiveLEDAddonEnabled": 0,
        },
        "macros": {
            "macroPin": -1, "macroBoardLedEnabled": True,
            "macroList": macro_list,
        },
        "splash": {"splashImage": _build_mock_splash()},
    }
    with MOCK_LOCK:
        MOCK_STATE["board"] = board_clean
        MOCK_STATE["slots"] = slots
        MOCK_STATE["store"] = store
        STATUS_CACHE.update({"ts": time.monotonic(), "reachable": True, "device": copy.deepcopy(store["firmware"]), "error": None})


MOCK_GET_MAP = {
    "/api/getFirmwareVersion": "firmware",
    "/api/getMemoryReport": "memory",
    "/api/getGamepadOptions": "gamepad",
    "/api/getPinMappings": "pins",
    "/api/getProfileOptions": "profiles",
    "/api/getKeyMappings": "keyboard",
    "/api/getDisplayOptions": "display",
    "/api/getLedOptions": "leds",
    "/api/getCustomTheme": "theme",
    "/api/getPeripheralOptions": "peripherals",
    "/api/getAddonsOptions": "addons",
    "/api/getMacroAddonOptions": "macros",
    "/api/getSplashImage": "splash",
}
MOCK_SET_MAP = {
    "/api/setGamepadOptions": "gamepad",
    "/api/setPinMappings": "pins",
    "/api/setProfileOptions": "profiles",
    "/api/setKeyMappings": "keyboard",
    "/api/setDisplayOptions": "display",
    "/api/setLedOptions": "leds",
    "/api/setCustomTheme": "theme",
    "/api/setPeripheralOptions": "peripherals",
    "/api/setAddonsOptions": "addons",
    "/api/setMacroAddonOptions": "macros",
    "/api/setSplashImage": "splash",
}


def _dir_size(path: Path) -> int:
    total = 0
    for root, _, files in os.walk(path):
        for fn in files:
            try:
                total += (Path(root) / fn).stat().st_size
            except OSError:
                pass
    return total


def _guess_backup_group(name: str, kind: str) -> str:
    if kind == "dir":
        # auto-flash.ps1: 2026-12-25_18-30-00_FlatboxRev4
        m = re.match(r"^\d{4}-\d{2}-\d{2}_\d{2}-\d{2}-\d{2}_(.+)$", name)
        return m.group(1) if m else "controller"
    if kind in ("zip", "bundle"):
        stem = Path(name).stem
        m = re.match(r"^(.+)_\d{4}-\d{2}-\d{2}_\d{2}-\d{2}-\d{2}$", stem)
        return m.group(1) if m else ("repo-zip" if kind == "zip" else "git-bundle")
    if kind == "json":
        stem = Path(name).stem
        m = re.match(r"^gp2040_([A-Za-z0-9-]+)_\d{4}-\d{2}-\d{2}", stem)
        return m.group(1) if m else "json"
    return "other"


def _scan_backups(base_dir: Path) -> list:
    bdir = (base_dir / "backups").resolve()
    if not bdir.is_dir():
        return []
    now = time.time()
    items = []
    try:
        entries = list(bdir.iterdir())
    except OSError:
        return []
    for p in entries:
        if p.name.startswith("."):
            continue
        try:
            st = p.stat()
        except OSError:
            continue
        if p.is_dir():
            kind = "dir"
            size = _dir_size(p)
        else:
            ext = p.suffix.lower()
            if ext == ".zip":
                kind = "zip"
            elif ext == ".bundle":
                kind = "bundle"
            elif ext == ".json":
                kind = "json"
            else:
                continue
            size = st.st_size
        mtime = st.st_mtime
        age_days = max(0.0, (now - mtime) / 86400.0)
        items.append({
            "name": p.name,
            "kind": kind,
            "group": _guess_backup_group(p.name, kind),
            "size_bytes": size,
            "mtime": mtime,
            "mtime_iso": dt.datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M"),
            "age_days": round(age_days, 1),
        })
    items.sort(key=lambda x: x["mtime"], reverse=True)
    return items


def _plan_retention(items: list, keep_per_group: int = 10, max_age_days: int = 30, scope: str = "all", mode: str = "both") -> dict:
    keep_per_group = max(0, int(keep_per_group))
    max_age_days = max(0, int(max_age_days))
    scope_kinds = {
        "all": {"dir", "zip", "bundle", "json"},
        "dirs": {"dir"},
        "archives": {"zip", "bundle"},
        "json": {"json"},
    }.get(scope, {"dir", "zip", "bundle", "json"})

    filtered = [dict(it) for it in items if it["kind"] in scope_kinds]
    grouped = {}
    for it in filtered:
        key = f"{it['kind']}:{it['group']}"
        grouped.setdefault(key, []).append(it)

    delete_count = 0
    delete_bytes = 0
    total_bytes = sum(it["size_bytes"] for it in filtered)

    for _, group_items in grouped.items():
        group_items.sort(key=lambda x: x["mtime"], reverse=True)
        for rank, it in enumerate(group_items):
            over_count = rank >= keep_per_group
            over_age = (max_age_days > 0) and (it["age_days"] >= max_age_days)
            if mode == "either":
                should_del = over_count or over_age
            else:
                should_del = (over_count and over_age) if max_age_days > 0 else over_count

            reasons = []
            if over_count:
                reasons.append(f"#{rank + 1} > {keep_per_group}")
            if over_age:
                reasons.append(f"{int(it['age_days'])}d ≥ {max_age_days}d")

            it["rank"] = rank + 1
            it["action"] = "delete" if should_del else "keep"
            it["reason"] = ", ".join(reasons) if should_del else (f"Top {rank + 1}/{keep_per_group}" if not over_count else f"Neu ({int(it['age_days'])}d)")
            if should_del:
                delete_count += 1
                delete_bytes += it["size_bytes"]

    filtered.sort(key=lambda x: x["mtime"], reverse=True)
    return {
        "total_count": len(filtered),
        "total_bytes": total_bytes,
        "keep_count": len(filtered) - delete_count,
        "delete_count": delete_count,
        "delete_bytes": delete_bytes,
        "items": filtered,
    }


def _ensure_ico(base_dir: Path):
    ico = base_dir / "icons" / "icon.ico"
    if ico.is_file() and ico.stat().st_size > 22:
        return ico
    png = base_dir / "icons" / "icon-192.png"
    if not png.is_file():
        return None
    png_data = png.read_bytes()
    if not png_data.startswith(b"\x89PNG\r\n\x1a\n"):
        return None
    try:
        # PNG-in-ICO (unterstützt ab Windows Vista, ohne Pillow)
        header = struct.pack("<HHH", 0, 1, 1)
        entry = struct.pack("<BBBBHHII", 192, 192, 0, 0, 1, 32, len(png_data), 22)
        ico.parent.mkdir(parents=True, exist_ok=True)
        ico.write_bytes(header + entry + png_data)
        return ico
    except OSError:
        return None


def _install_windows_shortcuts(base_dir: Path, where: str = "desktop") -> dict:
    if os.name != "nt":
        return {"ok": False, "error": "Windows-Verknüpfungen (.lnk) können nur unter Windows erstellt werden."}
    ps = shutil.which("powershell") or shutil.which("pwsh")
    if not ps:
        return {"ok": False, "error": "Weder powershell noch pwsh gefunden."}

    ico = _ensure_ico(base_dir)
    ico_str = f"{ico},0" if ico else ""

    specs = [
        ("Start-Hub.cmd", "GP2040-CE Hub.lnk", "Startet Bridge und GP2040-CE Tools Hub im Browser"),
        ("Start-Hub-App.cmd", "GP2040-CE Hub (App).lnk", "Startet GP2040-CE Tools Hub als eigenes App-Fenster"),
        ("Start-Hub-LAN.cmd", "GP2040-CE Hub (LAN).lnk", "Startet GP2040-CE Tools Hub mit LAN-Freigabe & Einmal-PIN"),
        ("Start-Hub-Mock.cmd", "GP2040-CE Hub (Mock).lnk", "Startet GP2040-CE Tools Hub im Mock-Controller-Testmodus"),
    ]
    targets = []
    if where in ("desktop", "both"):
        targets.append("Desktop")
    if where in ("startmenu", "both"):
        targets.append("Programs")

    jobs = []
    for cmd_name, lnk_name, desc in specs:
        cmd_path = base_dir / cmd_name
        if not cmd_path.is_file():
            continue
        for folder in targets:
            jobs.append({
                "folder": folder,
                "lnk": lnk_name,
                "target": str(cmd_path),
                "cwd": str(base_dir),
                "desc": desc,
                "icon": ico_str,
            })

    if not jobs:
        return {"ok": False, "error": "Keine Start-Hub*.cmd-Dateien im Hub-Ordner gefunden."}

    ps_script = (
        "$ErrorActionPreference='Stop';"
        "$ws = New-Object -ComObject WScript.Shell;"
        "$jobs = $env:GP2040_LNK_JSON | ConvertFrom-Json;"
        "foreach ($j in @($jobs)) {"
        "  $dir = $ws.SpecialFolders.Item($j.folder);"
        "  if ($j.folder -eq 'Programs') { $dir = Join-Path $dir 'GP2040-CE Hub'; New-Item -ItemType Directory -Force -Path $dir | Out-Null; }"
        "  $p = Join-Path $dir $j.lnk;"
        "  $sc = $ws.CreateShortcut($p);"
        "  $sc.TargetPath = $j.target;"
        "  $sc.WorkingDirectory = $j.cwd;"
        "  $sc.Description = $j.desc;"
        "  if ($j.icon) { $sc.IconLocation = $j.icon; }"
        "  $sc.Save();"
        "  Write-Output $p;"
        "}"
    )
    env = dict(os.environ)
    env["GP2040_LNK_JSON"] = json.dumps(jobs, ensure_ascii=False)
    res = subprocess.run([ps, "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", ps_script], capture_output=True, text=True, env=env)
    if res.returncode != 0:
        return {"ok": False, "error": (res.stderr or res.stdout or "PowerShell-Fehler").strip()}
    created = [line.strip() for line in res.stdout.splitlines() if line.strip()]
    return {"ok": True, "created": created, "icon": str(ico) if ico else None}


def _probe_controller(target: str, force: bool = False):
    if MOCK_STATE["enabled"]:
        with MOCK_LOCK:
            dev = copy.deepcopy(MOCK_STATE["store"].get("firmware") or {})
        return {"ts": time.monotonic(), "reachable": True, "device": dev, "error": None}
    now = time.monotonic()
    if not force and (now - STATUS_CACHE["ts"]) < STATUS_CACHE_TTL:
        return dict(STATUS_CACHE)

    url = f"{target}/api/getFirmwareVersion"
    req = urllib.request.Request(url, headers={"Connection": "close"}, method="GET")
    with API_LOCK:
        try:
            with OPENER.open(req, timeout=1.1) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
                dev = json.loads(raw) if raw.strip() else {}
                STATUS_CACHE.update({"ts": time.monotonic(), "reachable": True, "device": dev, "error": None})
        except Exception as e:
            STATUS_CACHE.update({"ts": time.monotonic(), "reachable": False, "device": None, "error": str(e)})
        finally:
            time.sleep(0.04)
    return dict(STATUS_CACHE)


class BridgeHandler(SimpleHTTPRequestHandler):
    target = "http://192.168.7.1"
    base_dir = Path(".").resolve()
    port = 8787

    # Fix für Windows-Registry-Einträge, die .js manchmal als text/plain ausliefern
    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".js": "application/javascript; charset=utf-8",
        ".mjs": "application/javascript; charset=utf-8",
        ".css": "text/css; charset=utf-8",
        ".html": "text/html; charset=utf-8",
        ".json": "application/json; charset=utf-8",
        ".webmanifest": "application/manifest+json; charset=utf-8",
        ".svg": "image/svg+xml",
        ".png": "image/png",
        ".ico": "image/x-icon",
        ".wasm": "application/wasm",
    }

    def guess_type(self, path):
        if os.path.basename(str(path)).lower() == "manifest.json":
            return "application/manifest+json; charset=utf-8"
        return super().guess_type(path)

    def _client_ip(self) -> str:
        addr = getattr(self, "client_address", None)
        return str(addr[0]) if addr and len(addr) > 0 else ""

    def _is_loopback(self) -> bool:
        return _is_loopback_ip(self._client_ip())

    def _get_session_token(self) -> str:
        hdr_tok = (self.headers.get("X-Bridge-Token") or "").strip()
        if hdr_tok:
            return hdr_tok
        cookie_hdr = self.headers.get("Cookie") or ""
        if not cookie_hdr:
            return ""
        jar = SimpleCookie()
        try:
            jar.load(cookie_hdr)
        except Exception:
            return ""
        m = jar.get(SESSION_COOKIE_NAME)
        return m.value.strip() if m else ""

    def _is_authenticated(self) -> bool:
        if not LAN_STATE["enabled"]:
            return True
        if self._is_loopback():
            return True
        tok = self._get_session_token()
        if not tok:
            return False
        now = time.monotonic()
        with AUTH_LOCK:
            _prune_sessions(now)
            sess = LAN_STATE["sessions"].get(tok)
            if not sess:
                return False
            sess["last_seen"] = now
            sess["last_seen_wall"] = time.time()
            return True

    def _same_host_origin(self, origin: str) -> bool:
        host = (self.headers.get("Host") or "").strip().lower()
        if not host or not origin:
            return False
        return origin.lower() in {f"http://{host}", f"https://{host}"}

    def _send_cors_headers(self):
        origin = (self.headers.get("Origin") or "").strip()
        req_headers = self.headers.get("Access-Control-Request-Headers", "Content-Type, Authorization, X-Bridge-Token")
        if self._is_loopback():
            self.send_header("Access-Control-Allow-Origin", origin if origin else "*")
            if origin:
                self.send_header("Vary", "Origin")
            self.send_header("Access-Control-Allow-Private-Network", "true")
        elif origin and self._same_host_origin(origin):
            self.send_header("Access-Control-Allow-Origin", origin)
            self.send_header("Vary", "Origin")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, PATCH, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", req_headers)
        self.send_header("Access-Control-Max-Age", "86400")

    def end_headers(self):
        self._send_cors_headers()
        clean = urllib.parse.urlsplit(getattr(self, "path", "")).path.lower()
        if clean.endswith("/sw.js") or clean == "/sw.js":
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Service-Worker-Allowed", "/")
        elif clean.endswith("/manifest.json") or clean == "/manifest.json":
            self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def _is_trusted_local_origin(self) -> bool:
        origin = (self.headers.get("Origin") or "").strip().lower()
        if self._is_loopback():
            if not origin or origin == "null":
                return True
            allowed = {
                f"http://127.0.0.1:{self.port}",
                f"http://localhost:{self.port}",
            }
            return origin in allowed
        # Remote LAN-Client: nur exakte Same-Host-Origin (kein fremdes Origin, kein sandboxed null)
        if not origin:
            return self.command == "GET" and self._is_authenticated()
        if origin == "null":
            return False
        return self._same_host_origin(origin) and self._is_authenticated()

    def _is_lan_readonly_client(self) -> bool:
        return bool(LAN_STATE["enabled"] and LAN_STATE["readonly"] and not self._is_loopback())

    def _can_run_tools(self) -> bool:
        if not self._is_trusted_local_origin():
            return False
        if self._is_loopback():
            return True
        if LAN_STATE["readonly"]:
            return False
        return bool(LAN_STATE["allow_tools"]) and self._is_authenticated()

    def _drain_body(self) -> None:
        try:
            length = int(self.headers.get("Content-Length", "0") or 0)
            if 0 < length <= 2 * 1024 * 1024:
                self.rfile.read(length)
        except Exception:
            pass

    def _require_access(self, clean_path: str, is_get: bool = False) -> bool:
        if not LAN_STATE["enabled"]:
            return True
        if self._is_loopback():
            return True
        if not _is_private_client_ip(self._client_ip()):
            if not is_get:
                self._drain_body()
            self._write_json(403, {"ok": False, "error": "Zugriff nur aus dem lokalen Heimnetz erlaubt."})
            return False
        if clean_path in ("/bridge/login", "/bridge/auth/status", "/bridge/auth/login", "/bridge/auth/logout", "/bridge/health", "/manifest.json", "/favicon.ico"):
            return True
        if clean_path.startswith("/icons/"):
            return True
        if self._is_authenticated():
            return True
        accept = (self.headers.get("Accept") or "").lower()
        is_html_nav = is_get and (
            clean_path == "/"
            or clean_path.lower().endswith(".html")
            or ("text/html" in accept and not clean_path.startswith(("/api/", "/bridge/")))
        )
        if is_html_nav:
            nxt = urllib.parse.quote(_sanitize_next_path(self.path), safe="/?=&")
            try:
                self.send_response(302)
                self.send_header("Location", f"/bridge/login?next={nxt}")
                self.send_header("Cache-Control", "no-store")
                self.send_header("Content-Length", "0")
                self.end_headers()
            except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
                pass
        else:
            if not is_get:
                self._drain_body()
            self._write_json(401, {"ok": False, "error": "Einmal-PIN erforderlich.", "auth_required": True})
        return False

    def _write_json(self, status, payload, extra_headers=None):
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        try:
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            if extra_headers:
                for hk, hv in extra_headers:
                    self.send_header(hk, hv)
            self.end_headers()
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            pass

    def _write_html(self, status, html_text):
        data = html_text.encode("utf-8")
        try:
            self.send_response(status)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            pass

    def _lan_urls(self) -> list:
        return [f"http://{ip}:{self.port}/gp2040-hub.html" for ip in LAN_STATE["lan_ips"]]

    def _handle_login_page(self, query: str):
        qs = urllib.parse.parse_qs(query)
        nxt = _sanitize_next_path((qs.get("next") or ["/gp2040-hub.html"])[0])
        if self._is_authenticated():
            try:
                self.send_response(302)
                self.send_header("Location", nxt)
                self.send_header("Cache-Control", "no-store")
                self.send_header("Content-Length", "0")
                self.end_headers()
            except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
                pass
            return
        safe_next_json = json.dumps(nxt).replace("<", "\u003c").replace(">", "\u003e").replace("&", "\u0026")
        self._write_html(200, LOGIN_PAGE_HTML.replace("__NEXT_JSON__", safe_next_json))

    def _handle_auth_status(self):
        is_lb = self._is_loopback()
        authed = self._is_authenticated()
        now = time.monotonic()
        with AUTH_LOCK:
            _prune_sessions(now)
            sess_count = len(LAN_STATE["sessions"])
            pin_val = LAN_STATE["pin"] if (LAN_STATE["enabled"] and is_lb and self._is_trusted_local_origin()) else None
        payload = {
            "ok": True,
            "lan_mode": bool(LAN_STATE["enabled"]),
            "readonly": bool(LAN_STATE["readonly"]),
            "is_loopback": is_lb,
            "authenticated": authed,
            "pin_required": bool(LAN_STATE["enabled"] and not is_lb and not authed),
            "allow_tools": bool(LAN_STATE["allow_tools"] and not LAN_STATE["readonly"]),
            "reusable_pin": bool(LAN_STATE["reusable_pin"]),
            "session_count": sess_count if (is_lb or authed) else 0,
            "lan_urls": self._lan_urls() if (LAN_STATE["enabled"] and (is_lb or authed)) else [],
            "mock_mode": bool(MOCK_STATE["enabled"]) if (is_lb or authed) else False,
            "mock_board": MOCK_STATE["board"] if (MOCK_STATE["enabled"] and (is_lb or authed)) else "",
            "mock_slots": MOCK_STATE["slots"] if (MOCK_STATE["enabled"] and (is_lb or authed)) else 0,
            "is_windows": os.name == "nt",
        }
        if pin_val is not None:
            payload["pin"] = pin_val
            payload["pin_formatted"] = _format_pin(pin_val)
        self._write_json(200, payload)

    def _handle_auth_login(self):
        if not LAN_STATE["enabled"]:
            return self._write_json(200, {"ok": True, "message": "LAN-Modus ist nicht aktiv."})
        origin = (self.headers.get("Origin") or "").strip()
        if not self._is_loopback():
            if not _is_private_client_ip(self._client_ip()):
                return self._write_json(403, {"ok": False, "error": "Nur lokales Heimnetz erlaubt."})
            if origin and not self._same_host_origin(origin):
                return self._write_json(403, {"ok": False, "error": "Ungültige Origin."})
        try:
            payload = self._read_json_body()
        except Exception as e:
            return self._write_json(400, {"ok": False, "error": f"Ungültiges JSON: {e}"})

        submitted = re.sub(r"[^0-9]", "", str(payload.get("pin") or ""))
        if len(submitted) != 6:
            return self._write_json(400, {"ok": False, "error": "Bitte einen 6-stelligen PIN eingeben."})

        ip = self._client_ip() or "unknown"
        now = time.monotonic()
        with AUTH_LOCK:
            _prune_sessions(now)
            fail_info = LAN_STATE["fails"].get(ip)
            if fail_info and now < fail_info.get("locked_until", 0.0):
                wait_s = max(1, int(fail_info["locked_until"] - now) + 1)
                return self._write_json(429, {
                    "ok": False,
                    "error": f"Zu viele Fehlversuche. Bitte {wait_s} Sekunden warten.",
                    "retry_after": wait_s,
                })

            current_pin = LAN_STATE["pin"] or ""
            if not current_pin or not secrets.compare_digest(submitted, current_pin):
                cnt = (fail_info["count"] if fail_info else 0) + 1
                if cnt >= MAX_PIN_FAILS:
                    LAN_STATE["fails"][ip] = {"count": 0, "locked_until": now + PIN_LOCKOUT_SEC}
                    print(f"[{time.strftime('%H:%M:%S')}] [LAN] WARNUNG: {ip} nach {MAX_PIN_FAILS} Fehlversuchen für {PIN_LOCKOUT_SEC}s gesperrt.")
                    return self._write_json(429, {
                        "ok": False,
                        "error": f"Falscher PIN. {PIN_LOCKOUT_SEC} Sekunden gesperrt.",
                        "retry_after": PIN_LOCKOUT_SEC,
                    })
                LAN_STATE["fails"][ip] = {"count": cnt, "locked_until": 0.0}
                left = MAX_PIN_FAILS - cnt
                return self._write_json(401, {
                    "ok": False,
                    "error": f"Falscher PIN ({left} Versuch{'e' if left != 1 else ''} übrig).",
                })

            # Erfolg: Fehlversuche löschen, Session erstellen, Einmal-PIN ggf. rotieren
            LAN_STATE["fails"].pop(ip, None)
            token = secrets.token_urlsafe(32)
            ua_raw = (self.headers.get("User-Agent") or "")[:160]
            wall_now = time.time()
            LAN_STATE["sessions"][token] = {
                "id": secrets.token_hex(6),
                "ip": ip,
                "ua": ua_raw,
                "device": _parse_user_agent(ua_raw),
                "created_at": now,
                "last_seen": now,
                "created_wall": wall_now,
                "last_seen_wall": wall_now,
            }
            new_pin_note = ""
            if not LAN_STATE["reusable_pin"]:
                LAN_STATE["pin"] = _generate_pin()
                new_pin_note = f" | Neuer Einmal-PIN: {_format_pin(LAN_STATE['pin'])}"
            print(f"[{time.strftime('%H:%M:%S')}] [LAN] Gerät angemeldet: {ip}{new_pin_note}")

        cookie = f"{SESSION_COOKIE_NAME}={token}; HttpOnly; SameSite=Lax; Path=/; Max-Age={SESSION_TTL_SEC}"
        self._write_json(200, {"ok": True}, extra_headers=[("Set-Cookie", cookie)])

    def _handle_auth_logout(self):
        self._drain_body()
        tok = self._get_session_token()
        if tok:
            with AUTH_LOCK:
                removed = LAN_STATE["sessions"].pop(tok, None)
            if removed:
                print(f"[{time.strftime('%H:%M:%S')}] [LAN] Gerät abgemeldet: {removed.get('ip')}")
        cookie = f"{SESSION_COOKIE_NAME}=; HttpOnly; SameSite=Lax; Path=/; Max-Age=0"
        self._write_json(200, {"ok": True}, extra_headers=[("Set-Cookie", cookie)])

    def _handle_auth_rotate_pin(self):
        self._drain_body()
        if not (self._is_loopback() and self._is_trusted_local_origin()):
            return self._write_json(403, {"ok": False, "error": "PIN kann nur direkt am Host-PC erneuert werden."})
        if not LAN_STATE["enabled"]:
            return self._write_json(400, {"ok": False, "error": "LAN-Modus ist nicht aktiv."})
        with AUTH_LOCK:
            LAN_STATE["pin"] = _generate_pin()
            pin = LAN_STATE["pin"]
        print(f"[{time.strftime('%H:%M:%S')}] [LAN] Neuer Einmal-PIN: {_format_pin(pin)}")
        self._write_json(200, {"ok": True, "pin": pin, "pin_formatted": _format_pin(pin)})

    def _handle_auth_revoke_all(self):
        self._drain_body()
        if not (self._is_loopback() and self._is_trusted_local_origin()):
            return self._write_json(403, {"ok": False, "error": "Sitzungen können nur direkt am Host-PC beendet werden."})
        if not LAN_STATE["enabled"]:
            return self._write_json(400, {"ok": False, "error": "LAN-Modus ist nicht aktiv."})
        with AUTH_LOCK:
            count = len(LAN_STATE["sessions"])
            LAN_STATE["sessions"].clear()
            LAN_STATE["fails"].clear()
            if not LAN_STATE["reusable_pin"]:
                LAN_STATE["pin"] = _generate_pin()
            pin = LAN_STATE["pin"]
        print(f"[{time.strftime('%H:%M:%S')}] [LAN] {count} Sitzung(en) beendet. Aktiver PIN: {_format_pin(pin)}")
        self._write_json(200, {"ok": True, "revoked": count, "pin": pin, "pin_formatted": _format_pin(pin)})

    def _handle_auth_sessions(self):
        if not (self._is_loopback() and self._is_trusted_local_origin()):
            return self._write_json(403, {"ok": False, "error": "Sitzungsliste nur direkt am Host-PC verfügbar."})
        now = time.monotonic()
        rows = []
        with AUTH_LOCK:
            _prune_sessions(now)
            for s in LAN_STATE["sessions"].values():
                rows.append({
                    "id": s.get("id", ""),
                    "ip": s.get("ip", ""),
                    "device": s.get("device") or _parse_user_agent(s.get("ua", "")),
                    "ua": s.get("ua", ""),
                    "created_at": dt.datetime.fromtimestamp(s.get("created_wall", time.time())).strftime("%H:%M:%S"),
                    "last_seen": dt.datetime.fromtimestamp(s.get("last_seen_wall", time.time())).strftime("%H:%M:%S"),
                    "idle_sec": max(0, int(now - s.get("last_seen", now))),
                })
        rows.sort(key=lambda r: r["idle_sec"])
        self._write_json(200, {"ok": True, "sessions": rows})

    def _handle_auth_revoke(self):
        try:
            payload = self._read_json_body()
        except Exception as e:
            return self._write_json(400, {"ok": False, "error": f"Ungültiges JSON: {e}"})
        if not (self._is_loopback() and self._is_trusted_local_origin()):
            return self._write_json(403, {"ok": False, "error": "Sitzungen können nur direkt am Host-PC beendet werden."})
        sid = str(payload.get("id") or "").strip()
        if not sid:
            return self._write_json(400, {"ok": False, "error": "Fehlende Session-ID."})
        removed = None
        with AUTH_LOCK:
            for tok, s in list(LAN_STATE["sessions"].items()):
                if secrets.compare_digest(str(s.get("id") or ""), sid):
                    removed = LAN_STATE["sessions"].pop(tok, None)
                    break
        if not removed:
            return self._write_json(404, {"ok": False, "error": "Sitzung nicht gefunden."})
        print(f"[{time.strftime('%H:%M:%S')}] [LAN] Sitzung getrennt: {removed.get('ip')} ({removed.get('device')})")
        self._write_json(200, {"ok": True, "revoked_ip": removed.get("ip")})

    def _handle_mock_api(self, clean_upstream: str, body_bytes):
        if clean_upstream == "/api/reboot":
            try:
                data = json.loads(body_bytes.decode("utf-8", errors="replace")) if body_bytes else {}
            except Exception:
                data = {}
            mode = data.get("bootMode", 0)
            with MOCK_LOCK:
                MOCK_STATE["reboots"] += 1
            print(f"[{time.strftime('%H:%M:%S')}] [MOCK] Reboot simuliert (bootMode={mode})")
            return self._write_json(200, {"ok": True, "mock": True, "bootMode": mode})

        if clean_upstream == "/api/resetSettings":
            _init_mock_store(MOCK_STATE["board"], MOCK_STATE["slots"])
            print(f"[{time.strftime('%H:%M:%S')}] [MOCK] resetSettings -> Standarddaten wiederhergestellt")
            return self._write_json(200, {"ok": True, "mock": True})

        if self.command == "GET" and clean_upstream in MOCK_GET_MAP:
            key = MOCK_GET_MAP[clean_upstream]
            with MOCK_LOCK:
                val = copy.deepcopy(MOCK_STATE["store"].get(key, {}))
            return self._write_json(200, val)

        if self.command in ("POST", "PUT", "PATCH") and clean_upstream in MOCK_SET_MAP:
            key = MOCK_SET_MAP[clean_upstream]
            try:
                data = json.loads(body_bytes.decode("utf-8", errors="replace")) if body_bytes else {}
            except Exception as e:
                return self._write_json(400, {"ok": False, "error": f"Ungültiges JSON: {e}"})
            if not isinstance(data, dict):
                return self._write_json(400, {"ok": False, "error": "JSON-Objekt erwartet."})
            with MOCK_LOCK:
                MOCK_STATE["store"][key] = data
            return self._write_json(200, {"ok": True, "mock": True})

        return self._write_json(404, {"ok": False, "error": f"Mock-Endpunkt nicht bekannt: {clean_upstream}"})

    def _handle_mock_reset(self):
        try:
            payload = self._read_json_body()
        except Exception:
            payload = {}
        if not (self._is_loopback() and self._is_trusted_local_origin()):
            return self._write_json(403, {"ok": False, "error": "Mock-Reset nur direkt am Host-PC erlaubt."})
        if not MOCK_STATE["enabled"]:
            return self._write_json(400, {"ok": False, "error": "Mock-Modus ist nicht aktiv (starte mit --mock)."})
        board = str(payload.get("board") or MOCK_STATE["board"]).strip()
        try:
            slots = int(payload.get("slots") or MOCK_STATE["slots"])
        except (TypeError, ValueError):
            slots = MOCK_STATE["slots"]
        _init_mock_store(board, slots)
        print(f"[{time.strftime('%H:%M:%S')}] [MOCK] Zurückgesetzt -> {MOCK_STATE['board']} ({MOCK_STATE['slots']} Slots)")
        self._write_json(200, {"ok": True, "board": MOCK_STATE["board"], "slots": MOCK_STATE["slots"]})

    def _handle_backups_list(self):
        items = _scan_backups(self.base_dir)
        self._write_json(200, {"ok": True, "items": items, "total_bytes": sum(i["size_bytes"] for i in items)})

    def _handle_backups_retention(self):
        try:
            payload = self._read_json_body()
        except Exception as e:
            return self._write_json(400, {"ok": False, "error": f"Ungültiges JSON: {e}"})
        if not (self._is_loopback() and self._is_trusted_local_origin()):
            return self._write_json(403, {"ok": False, "error": "Backup-Retention nur direkt am Host-PC verfügbar."})
        items = _scan_backups(self.base_dir)
        try:
            keep_n = int(payload.get("keep_per_group", 10))
            max_age = int(payload.get("max_age_days", 30))
        except (TypeError, ValueError):
            return self._write_json(400, {"ok": False, "error": "Ungültige Zahlenwerte."})
        scope = str(payload.get("scope") or "all")
        mode = str(payload.get("mode") or "both")
        plan = _plan_retention(items, keep_per_group=keep_n, max_age_days=max_age, scope=scope, mode=mode)
        self._write_json(200, {"ok": True, "dry_run": True, **plan})

    def _handle_backups_delete(self):
        try:
            payload = self._read_json_body()
        except Exception as e:
            return self._write_json(400, {"ok": False, "error": f"Ungültiges JSON: {e}"})
        if not (self._is_loopback() and self._is_trusted_local_origin()):
            return self._write_json(403, {"ok": False, "error": "Backups dürfen nur direkt am Host-PC gelöscht werden."})
        names = payload.get("names")
        if not isinstance(names, list) or not names:
            return self._write_json(400, {"ok": False, "error": "Keine Dateinamen angegeben."})
        bdir = (self.base_dir / "backups").resolve()
        if not bdir.is_dir():
            return self._write_json(404, {"ok": False, "error": "Ordner backups/ existiert nicht."})
        deleted = []
        errors = []
        freed = 0
        for raw_name in names:
            name = str(raw_name or "").strip()
            if not name or "/" in name or "\\" in name or name in (".", "..") or name.startswith("."):
                errors.append(f"Ungültiger Name: {name}")
                continue
            target = (bdir / name).resolve()
            if not _is_within(target, bdir) or target == bdir or not target.exists():
                errors.append(f"Nicht gefunden: {name}")
                continue
            try:
                sz = _dir_size(target) if target.is_dir() else target.stat().st_size
                if target.is_dir():
                    shutil.rmtree(target)
                else:
                    target.unlink()
                deleted.append(name)
                freed += sz
            except OSError as e:
                errors.append(f"{name}: {e}")
        print(f"[{time.strftime('%H:%M:%S')}] [BACKUP] {len(deleted)} Eintrag/Einträge gelöscht ({freed / (1024 * 1024):.2f} MB frei).")
        self._write_json(200, {"ok": True, "deleted": deleted, "freed_bytes": freed, "errors": errors})

    def _handle_shortcuts_install(self):
        try:
            payload = self._read_json_body()
        except Exception:
            payload = {}
        if not (self._is_loopback() and self._is_trusted_local_origin()):
            return self._write_json(403, {"ok": False, "error": "Verknüpfungen können nur direkt am Host-PC erstellt werden."})
        where = str(payload.get("where") or "desktop").strip().lower()
        if where not in ("desktop", "startmenu", "both"):
            return self._write_json(400, {"ok": False, "error": "where muss desktop, startmenu oder both sein."})
        res = _install_windows_shortcuts(self.base_dir, where=where)
        self._write_json(200 if res.get("ok") else 400, res)

    def _read_json_body(self):
        length = int(self.headers.get("Content-Length", "0") or 0)
        if length <= 0:
            return {}
        if length > 2 * 1024 * 1024:
            raise ValueError("Payload zu groß")
        raw = self.rfile.read(length).decode("utf-8", errors="replace")
        return json.loads(raw) if raw.strip() else {}

    def _proxy_api(self, upstream_path: str):
        clean_check = upstream_path.split("?", 1)[0]
        if self._is_lan_readonly_client() and (self.command != "GET" or clean_check == "/api/resetSettings"):
            self._drain_body()
            return self._write_json(403, {"ok": False, "error": "LAN-Lese-Modus aktiv (--lan-readonly): Schreibzugriffe sind gesperrt."})
        length = int(self.headers.get("Content-Length", "0") or 0)
        body = self.rfile.read(length) if length > 0 else None
        if MOCK_STATE["enabled"]:
            return self._handle_mock_api(clean_check, body)
        url = f"{self.target}{upstream_path}"

        headers = {"Connection": "close"}  # TCP-Slot auf RP2040/lwIP sofort freigeben
        ctype = self.headers.get("Content-Type")
        if ctype:
            headers["Content-Type"] = ctype

        clean_upstream = upstream_path.split("?", 1)[0]
        is_fw = clean_upstream == "/api/getFirmwareVersion"
        is_reboot = clean_upstream == "/api/reboot"
        if is_fw:
            timeout = 1.2
        elif self.command in ("POST", "PUT", "PATCH", "DELETE"):
            timeout = 30.0
        else:
            timeout = 20.0
        req = urllib.request.Request(url, data=body, headers=headers, method=self.command)

        with API_LOCK:
            try:
                with OPENER.open(req, timeout=timeout) as resp:
                    resp_body = resp.read()
                    resp_type = resp.headers.get("Content-Type", "application/json")
                    status = resp.status
                    if is_fw and status == 200:
                        try:
                            dev = json.loads(resp_body.decode("utf-8", errors="replace"))
                            STATUS_CACHE.update({"ts": time.monotonic(), "reachable": True, "device": dev, "error": None})
                        except Exception:
                            pass
                    if is_reboot:
                        STATUS_CACHE.update({"ts": 0.0, "reachable": False, "device": None, "error": "Reboot ausgelöst"})
            except urllib.error.HTTPError as e:
                resp_body = e.read()
                resp_type = e.headers.get("Content-Type", "application/json")
                status = e.code
            except (urllib.error.URLError, TimeoutError, OSError) as e:
                if is_fw or is_reboot:
                    STATUS_CACHE.update({"ts": 0.0 if is_reboot else time.monotonic(), "reachable": False, "device": None, "error": str(e)})
                self._write_json(502, {"ok": False, "error": f"Controller nicht erreichbar: {e}"})
                return
            finally:
                time.sleep(0.05)  # Kurze Atempause für lwIP

        try:
            self.send_response(status)
            self.send_header("Content-Type", resp_type)
            self.send_header("Content-Length", str(len(resp_body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(resp_body)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            pass

    def _handle_diag(self):
        if not self._is_trusted_local_origin():
            return self._write_json(403, {"ok": False, "error": "Nur lokal erlaubt."})
        st = _probe_controller(self.target, force=False)
        dev = st["device"] or {}
        _, _, nuke_rel = _discover_uf2_files(self.base_dir)
        prereqs = {
            "powershell": bool(shutil.which("powershell") or shutil.which("pwsh")),
            "curl": bool(shutil.which("curl.exe") or shutil.which("curl")),
            "gh": bool(shutil.which("gh")),
            "flash_nuke": nuke_rel,
        }
        expected = [
            ("gp2040-hub.html", True),
            ("gp2040-ce-macros-offline.html", True),
            ("fleet-manager.html", True),
            ("gpio-pinout-planner.html", True),
            ("eeprom-budget-calc.html", True),
            ("profile-matrix.html", True),
            ("flash-bank-builder.html", True),
            ("boardconfig-diff.html", True),
            ("combo-timing-analyzer.html", True),
            ("oled-splash-editor.html", True),
            ("pico2w-wireless.html", True),
            ("hub-diagnostics.html", True),
            ("usb-power-budget.html", True),
            ("uf2-inspector.html", True),
            ("web-serial-monitor.html", True),
            ("web-config.html", True),
            ("manifest.json", True),
            ("sw.js", False),
            ("icons/icon.svg", True),
            ("icons/icon-192.png", True),
            ("icons/icon-512.png", True),
            ("icons/icon-maskable-512.png", False),
            ("icons/icon.ico", False),
            ("gp2040-bridge.py", True),
            ("Start-Hub.cmd", True),
            ("Start-Hub-LAN.cmd", False),
            ("Start-Hub-Mock.cmd", False),
            ("Backup-GP2040-Repo.py", True),
            ("tools/auto-flash.ps1", True),
            ("tools/Flash-Flatbox.py", True),
            ("tools/Flash-Haute42.py", True),
            ("tools/FlashPico2W.py", True),
            ("tools/Fleet-Manager.py", True),
            ("gp2040-bridge-client.js", False),
            ("macro-validator.js", False),
            ("gp2040-macro-api.js", False),
            ("gp2040_ce_hitbox_macro_studio.html", False),
            ("tools/flash_nuke.uf2", False),
        ]
        files = []
        for rel, req in expected:
            p = (self.base_dir / rel).resolve()
            exists = p.is_file() and _is_within(p, self.base_dir)
            size = p.stat().st_size if exists else 0
            files.append({"path": rel, "required": req, "exists": exists, "size": size})
        self._write_json(200, {
            "ok": True,
            "version": "2.4",
            "lan_mode": bool(LAN_STATE["enabled"]),
            "lan_readonly": bool(LAN_STATE["readonly"]),
            "lan_allow_tools": bool(LAN_STATE["allow_tools"] and not LAN_STATE["readonly"]),
            "mock_mode": bool(MOCK_STATE["enabled"]),
            "mock_board": MOCK_STATE["board"] if MOCK_STATE["enabled"] else "",
            "mock_slots": MOCK_STATE["slots"] if MOCK_STATE["enabled"] else 0,
            "python": sys.version.split()[0],
            "platform": sys.platform,
            "base_dir": str(self.base_dir),
            "port": self.port,
            "target": self.target,
            "controller_reachable": st["reachable"],
            "board": dev.get("boardConfig") or "",
            "firmware": dev.get("version") or "",
            "prereqs": prereqs,
            "gh_auth_ok": _check_gh_auth(),
            "files": files,
        })

    def _handle_set_target(self):
        if not self._is_trusted_local_origin():
            self._drain_body()
            return self._write_json(403, {"ok": False, "error": "Zielwechsel nur direkt lokal erlaubt."})
        try:
            payload = self._read_json_body()
        except Exception as e:
            return self._write_json(400, {"ok": False, "error": f"Ungültiges JSON: {e}"})
        raw = str(payload.get("target") or "").strip().rstrip("/")
        if not _is_safe_local_target(raw):
            return self._write_json(400, {"ok": False, "error": "Ungültiges Ziel: nur http(s):// zu localhost, privaten LAN-IPs oder *.local erlaubt."})
        BridgeHandler.target = raw
        STATUS_CACHE.update({"ts": 0.0, "reachable": False, "device": None, "error": "Ziel gewechselt"})
        print(f"[{time.strftime('%H:%M:%S')}] [BRIDGE] Ziel-Controller gewechselt -> {raw}")
        self._write_json(200, {"ok": True, "target": raw})

    def _handle_list_tools(self):
        defs = _get_tool_definitions(self.base_dir)
        items = []
        for t in defs.values():
            script_ok = t["script"] is not None
            ps1_ok = (not t["requires_ps1"]) or (t["ps1"] is not None)
            missing = []
            if not script_ok:
                missing.append(f"{t['id']}-Skript (.py)")
            if t["requires_ps1"] and not ps1_ok:
                missing.append("auto-flash.ps1")
            items.append({
                "id": t["id"],
                "label": t["label"],
                "kind": t["kind"],
                "ready": script_ok and ps1_ok,
                "script_found": script_ok,
                "ps1_found": ps1_ok,
                "missing": missing,
                "default_console": t["default_console"] and (os.name == "nt"),
            })
        uf2_files, _, nuke_rel = _discover_uf2_files(self.base_dir)
        prereqs = {
            "powershell": bool(shutil.which("powershell") or shutil.which("pwsh")),
            "curl": bool(shutil.which("curl.exe") or shutil.which("curl")),
            "gh": bool(shutil.which("gh")),
            "flash_nuke": nuke_rel,
        }
        self._write_json(200, {
            "ok": True,
            "base_dir": str(self.base_dir),
            "platform": sys.platform,
            "trusted_origin": self._is_trusted_local_origin(),
            "is_loopback": self._is_loopback(),
            "lan_mode": bool(LAN_STATE["enabled"]),
            "lan_tools_disabled": bool(LAN_STATE["enabled"] and not self._is_loopback() and (not LAN_STATE["allow_tools"] or LAN_STATE["readonly"])),
            "lan_readonly": bool(LAN_STATE["readonly"]),
            "can_run_tools": self._can_run_tools(),
            "prereqs": prereqs,
            "uf2_files": uf2_files,
            "tools": items,
        })

    def _handle_run_tool(self):
        if not self._is_trusted_local_origin():
            self._drain_body()
            return self._write_json(403, {
                "ok": False,
                "error": "Lokale Skript-Ausführung ist von dieser Origin gesperrt.",
            })
        if not self._is_loopback() and (not LAN_STATE["allow_tools"] or LAN_STATE["readonly"]):
            self._drain_body()
            return self._write_json(403, {
                "ok": False,
                "error": "Skript-Ausführung im LAN ist gesperrt. Starte die Bridge mit '--lan --lan-allow-tools' (ohne --lan-readonly), um sie für angemeldete Geräte zu erlauben.",
            })
        try:
            payload = self._read_json_body()
        except Exception as e:
            return self._write_json(400, {"ok": False, "error": f"Ungültiges JSON: {e}"})

        tool_id = str(payload.get("id", "")).strip()
        defs = _get_tool_definitions(self.base_dir)
        if tool_id not in defs:
            return self._write_json(404, {"ok": False, "error": f"Unbekanntes Tool: {tool_id}"})

        t = defs[tool_id]
        if t["script"] is None:
            return self._write_json(400, {"ok": False, "error": f"Skript für '{tool_id}' nicht gefunden."})
        if t["requires_ps1"] and t["ps1"] is None:
            return self._write_json(400, {"ok": False, "error": "tools/auto-flash.ps1 wurde nicht gefunden. Bitte in den Ordner 'tools/' legen."})

        cmd = [sys.executable, "-u", str(t["script"])]
        opts = payload.get("options") if isinstance(payload.get("options"), dict) else {}

        # Nur explizit erlaubte Flags (kein freies Shell-Injection-Risiko)
        if t["kind"] == "backup":
            if opts.get("bundle") is True:
                cmd.append("--bundle")
            if opts.get("include_git") is True:
                cmd.append("--include-git")
        elif t["kind"] == "flash":
            if opts.get("no_bootsel") is True:
                cmd.append("--no-bootsel")
            if opts.get("macros_only") is True:
                cmd.append("-MacrosOnly")
            if opts.get("include_published") is True:
                cmd.append("-IncludePublished")
            if opts.get("skip_backup") is True:
                cmd.append("-SkipBackup")
            if opts.get("skip_restore") is True:
                cmd.append("-SkipRestore")
            if opts.get("flash_nuke") is True:
                _, nuke_path, _ = _discover_uf2_files(self.base_dir)
                if nuke_path is None:
                    return self._write_json(400, {"ok": False, "error": "flash_nuke.uf2 nicht gefunden (z. B. in tools/flash_nuke.uf2 ablegen)."})
                cmd.extend(["-FlashNukePath", str(nuke_path)])
            local_uf2 = str(opts.get("local_uf2") or "").strip()
            if local_uf2:
                candidate = (self.base_dir / local_uf2).resolve()
                if not (_is_within(candidate, self.base_dir) and candidate.is_file() and candidate.suffix.lower() == ".uf2"):
                    return self._write_json(400, {"ok": False, "error": f"Ungültige lokale UF2-Datei: {local_uf2}"})
                cmd.extend(["-LocalUf2", str(candidate)])
            if opts.get("use_bridge_url", True) is True:
                cmd.extend(["-BaseUrl", f"http://{HOST}:{self.port}"])

        use_console = bool(opts.get("console", t["default_console"])) and (os.name == "nt")
        run_cwd = self.base_dir
        job_id = uuid.uuid4().hex[:10]
        now = time.strftime("%H:%M:%S")

        if use_console:
            # Direkt via CREATE_NEW_CONSOLE + --pause starten (vermeidet cmd.exe-Quoting-Fehler bei Leerzeichen im Pfad)
            creation = getattr(subprocess, "CREATE_NEW_CONSOLE", 0)
            try:
                subprocess.Popen([*cmd, "--pause"], cwd=str(run_cwd), creationflags=creation)
            except Exception as e:
                return self._write_json(500, {"ok": False, "error": f"Start fehlgeschlagen: {e}"})
            print(f"[{now}] [TOOL] Gestartet im Konsolenfenster: {tool_id}")
            return self._write_json(200, {
                "ok": True,
                "job_id": job_id,
                "mode": "console",
                "message": f"'{t['label']}' wurde in einem neuen Konsolenfenster gestartet.",
            })

        # Hintergrund-Ausführung mit Live-Log-Capture
        with JOBS_LOCK:
            # Alte Jobs begrenzen
            if len(JOBS) > 20:
                oldest = list(JOBS.keys())[:-20]
                for k in oldest:
                    JOBS.pop(k, None)
            JOBS[job_id] = {
                "id": job_id,
                "tool_id": tool_id,
                "label": t["label"],
                "status": "running",
                "returncode": None,
                "started_at": now,
                "lines": [f"[{now}] Starte {t['label']}…"],
            }

        def _runner():
            try:
                proc = subprocess.Popen(
                    cmd,
                    cwd=str(run_cwd),
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                )
                assert proc.stdout is not None
                for line in proc.stdout:
                    with JOBS_LOCK:
                        JOBS[job_id]["lines"].append(line.rstrip("\r\n"))
                        if len(JOBS[job_id]["lines"]) > 400:
                            JOBS[job_id]["lines"] = JOBS[job_id]["lines"][-400:]
                rc = proc.wait()
                with JOBS_LOCK:
                    JOBS[job_id]["returncode"] = rc
                    JOBS[job_id]["status"] = "done" if rc == 0 else "error"
            except Exception as e:
                with JOBS_LOCK:
                    JOBS[job_id]["lines"].append(f"[FEHLER] {e}")
                    JOBS[job_id]["returncode"] = -1
                    JOBS[job_id]["status"] = "error"

        threading.Thread(target=_runner, daemon=True).start()
        print(f"[{now}] [TOOL] Hintergrund-Job {job_id}: {tool_id}")
        self._write_json(200, {"ok": True, "job_id": job_id, "mode": "capture"})

    def _handle_job_status(self, job_id: str):
        with JOBS_LOCK:
            job = JOBS.get(job_id)
            if not job:
                return self._write_json(404, {"ok": False, "error": "Job nicht gefunden"})
            snap = dict(job)
            snap["lines"] = list(job["lines"])
        self._write_json(200, {"ok": True, "job": snap})

    def _is_forbidden_static(self, clean_path: str) -> bool:
        parts = [p for p in urllib.parse.unquote(clean_path).split("/") if p]
        if any(p.startswith(".git") or p == "__pycache__" for p in parts):
            return True
        name = parts[-1].lower() if parts else ""
        if name.endswith((".cmd", ".bat", ".py", ".ps1", ".env", ".pem", ".key")):
            return True
        return False

    def do_OPTIONS(self):
        if LAN_STATE["enabled"] and not self._is_loopback() and not _is_private_client_ip(self._client_ip()):
            return self._write_json(403, {"ok": False, "error": "Nur lokales Heimnetz erlaubt."})
        self.send_response(204)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlsplit(self.path)
        clean_path = parsed.path

        if not self._require_access(clean_path, is_get=True):
            return

        if clean_path == "/bridge/login":
            return self._handle_login_page(parsed.query)
        if clean_path == "/bridge/auth/status":
            return self._handle_auth_status()
        if clean_path == "/bridge/auth/sessions":
            return self._handle_auth_sessions()
        if clean_path == "/bridge/backups":
            return self._handle_backups_list()
        if clean_path == "/bridge/health":
            authed = self._is_authenticated()
            info = {
                "ok": True,
                "version": "2.4",
                "port": self.port,
                "lan_mode": bool(LAN_STATE["enabled"]),
                "auth_required": bool(LAN_STATE["enabled"] and not authed),
                "tools_available": True,
            }
            if authed:
                info["target"] = "mock://gp2040-ce" if MOCK_STATE["enabled"] else self.target
                info["lan_readonly"] = bool(LAN_STATE["readonly"])
                info["lan_allow_tools"] = bool(LAN_STATE["allow_tools"] and not LAN_STATE["readonly"])
                info["mock_mode"] = bool(MOCK_STATE["enabled"])
                info["mock_board"] = MOCK_STATE["board"] if MOCK_STATE["enabled"] else ""
                info["mock_slots"] = MOCK_STATE["slots"] if MOCK_STATE["enabled"] else 0
            return self._write_json(200, info)
        if clean_path == "/bridge/status":
            st = _probe_controller(self.target, force=("force=1" in parsed.query))
            dev = st["device"] or {}
            return self._write_json(200, {
                "ok": True,
                "controller_reachable": st["reachable"],
                "target": self.target,
                "firmware": dev.get("version") or "",
                "board": dev.get("boardConfig") or "",
                "device": dev if st["reachable"] else None,
            })
        if clean_path == "/bridge/diag":
            return self._handle_diag()
        if clean_path == "/bridge/tools":
            return self._handle_list_tools()
        if clean_path.startswith("/bridge/tools/job/"):
            job_id = clean_path.rsplit("/", 1)[-1]
            return self._handle_job_status(job_id)
        if clean_path.startswith("/bridge/api/"):
            rest = self.path[len("/bridge"):]  # -> /api/...
            return self._proxy_api(rest)
        if clean_path.startswith("/api/"):
            return self._proxy_api(self.path)

        if self._is_forbidden_static(clean_path):
            return self.send_error(403, "Forbidden")

        # Falls / aufgerufen wird und keine index.html existiert, direkt auf gp2040-hub.html leiten
        if clean_path == "/" and not (self.base_dir / "index.html").is_file() and (self.base_dir / "gp2040-hub.html").is_file():
            self.path = "/gp2040-hub.html" + (f"?{parsed.query}" if parsed.query else "")

        super().do_GET()

    def _dispatch_write(self):
        clean_path = urllib.parse.urlsplit(self.path).path
        if not self._require_access(clean_path, is_get=False):
            return
        if clean_path == "/bridge/auth/login" and self.command == "POST":
            return self._handle_auth_login()
        if clean_path == "/bridge/auth/logout" and self.command == "POST":
            return self._handle_auth_logout()
        if clean_path == "/bridge/auth/rotate-pin" and self.command == "POST":
            return self._handle_auth_rotate_pin()
        if clean_path == "/bridge/auth/revoke-all" and self.command == "POST":
            return self._handle_auth_revoke_all()
        if clean_path == "/bridge/auth/revoke" and self.command == "POST":
            return self._handle_auth_revoke()
        if clean_path == "/bridge/mock/reset" and self.command == "POST":
            return self._handle_mock_reset()
        if clean_path == "/bridge/backups/retention" and self.command == "POST":
            return self._handle_backups_retention()
        if clean_path == "/bridge/backups/delete" and self.command == "POST":
            return self._handle_backups_delete()
        if clean_path == "/bridge/shortcuts/install" and self.command == "POST":
            return self._handle_shortcuts_install()
        if self._is_lan_readonly_client():
            self._drain_body()
            return self._write_json(403, {"ok": False, "error": "LAN-Lese-Modus aktiv (--lan-readonly): Schreibzugriffe sind gesperrt."})
        if clean_path == "/bridge/target" and self.command == "POST":
            return self._handle_set_target()
        if clean_path == "/bridge/tools/run" and self.command == "POST":
            return self._handle_run_tool()
        if clean_path.startswith("/bridge/api/"):
            rest = self.path[len("/bridge"):]
            return self._proxy_api(rest)
        if clean_path.startswith("/api/"):
            return self._proxy_api(self.path)
        self.send_error(404, "Not Found")

    do_POST = _dispatch_write
    do_PUT = _dispatch_write
    do_PATCH = _dispatch_write
    do_DELETE = _dispatch_write

    def log_message(self, fmt, *args):
        msg = fmt % args
        if any(skip in msg for skip in ("getFirmwareVersion", "/bridge/health", "/bridge/status", "/bridge/auth/status", "/bridge/tools/job/")):
            return  # Heartbeat/Job-Polling nicht in die Konsole spammen
        print(f"[{time.strftime('%H:%M:%S')}] {msg}")


class SilentThreadingServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def main():
    parser = argparse.ArgumentParser(description="GP2040-CE Unified Hub Bridge")
    parser.add_argument("--port", type=int, default=8787, help="Lokaler Port (Standard: 8787)")
    parser.add_argument("--target", default="http://192.168.7.1", help="Controller-URL")
    parser.add_argument("--open", action="store_true", help="Hub direkt im Browser öffnen")
    parser.add_argument("--tab", default="", help="Optionaler Start-Tab beim Öffnen (z. B. fleet)")
    parser.add_argument("--lan", action="store_true", help="Im lokalen Heimnetz (0.0.0.0) mit 6-stelligem Einmal-PIN freigeben")
    parser.add_argument("--pin", default=None, help="Optionaler fester 6-stelliger Start-PIN für --lan")
    parser.add_argument("--reusable-pin", action="store_true", help="PIN nach Anmeldung nicht automatisch neu generieren")
    parser.add_argument("--lan-allow-tools", action="store_true", help="Lokale Flash-/Backup-Skripte auch für angemeldete LAN-Geräte erlauben")
    parser.add_argument("--lan-readonly", action="store_true", help="LAN-Gäste dürfen nur lesen (keine POST-Writes/Reset/Skripte)")
    parser.add_argument("--mock", action="store_true", help="Ohne Controller gegen simulierten In-Memory GP2040-CE starten")
    parser.add_argument("--mock-board", default="FlatboxRev4", help="Board-Name für --mock (Standard: FlatboxRev4)")
    parser.add_argument("--mock-slots", type=int, default=10, help="Makro-Slot-Anzahl für --mock (6-24, Standard: 10)")
    parser.add_argument(
        "--install-shortcut",
        nargs="?",
        const="desktop",
        choices=("desktop", "startmenu", "both"),
        default=None,
        help="Erstellt Windows-.lnk-Verknüpfungen (desktop, startmenu oder both) und beendet sich",
    )
    args = parser.parse_args()

    base_dir = Path(__file__).resolve().parent
    if args.install_shortcut is not None:
        res = _install_windows_shortcuts(base_dir, where=args.install_shortcut)
        if not res.get("ok"):
            print(f"[FEHLER] {res.get('error')}")
            return
        print(f"[OK] {len(res['created'])} Verknüpfung(en) erstellt:")
        for p in res["created"]:
            print(f"     - {p}")
        if res.get("icon"):
            print(f"     Icon: {res['icon']}")
        return

    if args.pin is not None and not re.fullmatch(r"\d{6}", args.pin.strip()):
        print("[FEHLER] --pin muss genau 6 Ziffern enthalten (z. B. --pin 482917).")
        return

    if args.mock:
        MOCK_STATE["enabled"] = True
        _init_mock_store(args.mock_board, args.mock_slots)

    bind_host = "0.0.0.0" if args.lan else HOST
    if args.lan:
        LAN_STATE["enabled"] = True
        LAN_STATE["readonly"] = bool(args.lan_readonly)
        LAN_STATE["allow_tools"] = bool(args.lan_allow_tools and not args.lan_readonly)
        LAN_STATE["reusable_pin"] = bool(args.reusable_pin)
        LAN_STATE["pin"] = args.pin.strip() if args.pin else _generate_pin()
        LAN_STATE["lan_ips"] = _get_lan_ips()

    BridgeHandler.target = args.target.rstrip("/")
    BridgeHandler.base_dir = base_dir
    BridgeHandler.port = args.port
    handler = functools.partial(BridgeHandler, directory=str(base_dir))

    try:
        server = SilentThreadingServer((bind_host, args.port), handler)
    except OSError as e:
        print(f"[FEHLER] Port {args.port} konnte nicht gebunden werden: {e}")
        print("Läuft die Bridge eventuell schon in einem anderen Fenster?")
        return

    base_url = f"http://{HOST}:{args.port}"
    hub_exists = (base_dir / "gp2040-hub.html").is_file()
    qs = f"?tab={args.tab}" if args.tab else ""
    open_url = f"{base_url}/gp2040-hub.html{qs}" if hub_exists else base_url

    print("==================================================")
    print(f" GP2040-CE Hub Bridge v2.4: {base_url}")
    if hub_exists:
        print(f" Tools Hub (lokal)       : {open_url}")
    if MOCK_STATE["enabled"]:
        print(f" Ziel-Controller         : MOCK ({MOCK_STATE['board']}, {MOCK_STATE['slots']} Slots, In-Memory)")
    else:
        print(f" Ziel-Controller         : {BridgeHandler.target}")
    print(f" Statischer Ordner       : {base_dir}")
    if args.lan:
        print("--------------------------------------------------")
        print(" LAN-FREIGABE AKTIV (0.0.0.0 · nur Heimnetz-IPs)")
        for ip in LAN_STATE["lan_ips"]:
            print(f"   Handy / Tablet        : http://{ip}:{args.port}/")
        if not LAN_STATE["lan_ips"]:
            print(f"   Handy / Tablet        : http://<DEINE-PC-IP>:{args.port}/")
        pin_kind = "PIN (wiederverwendbar)" if LAN_STATE["reusable_pin"] else "Einmal-PIN (rotiert)"
        print(f"   {pin_kind:22}: {_format_pin(LAN_STATE['pin'])}")
        print(f"   Schreibzugriff (LAN)  : {'NUR LESEN (--lan-readonly)' if LAN_STATE['readonly'] else 'ERLAUBT (nach PIN)'}")
        print(f"   Skripte im LAN        : {'ERLAUBT (--lan-allow-tools)' if LAN_STATE['allow_tools'] else 'GESPERRT (Standard)'}")
        print("   Hinweis: Auf Windows ggf. Firewall fuer privates Netzwerk erlauben.")
    print(" Beenden mit Strg+C")
    print("==================================================")

    if args.open:
        threading.Timer(0.4, lambda: webbrowser.open(open_url)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[STOP] Bridge beendet.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
