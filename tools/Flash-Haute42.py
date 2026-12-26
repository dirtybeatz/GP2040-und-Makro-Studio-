#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import shutil
import subprocess
import sys
from pathlib import Path

BOARD_FILTER = "Haute42COSMOX"
EXTRA_DEFAULTS = ["-AutoBootsel"]


def _pause_if_requested(do_pause: bool) -> None:
    if not do_pause:
        return
    try:
        input("\nEnter zum Schliessen druecken...")
    except (EOFError, KeyboardInterrupt):
        pass


def main() -> int:
    raw_args = list(sys.argv[1:])
    do_pause = False
    if "--pause" in raw_args:
        raw_args.remove("--pause")
        do_pause = True

    rc = 1
    try:
        script_dir = Path(__file__).resolve().parent
        candidates = (
            script_dir / "auto-flash.ps1",
            script_dir / "tools" / "auto-flash.ps1",
            script_dir.parent / "tools" / "auto-flash.ps1",
            script_dir.parent / "auto-flash.ps1",
        )
        ps1 = next((p for p in candidates if p.is_file()), None)
        if ps1 is None:
            print(f"[FEHLER] auto-flash.ps1 nicht gefunden (gesucht ab {script_dir})", flush=True)
            return 1

        ps = shutil.which("powershell") or shutil.which("pwsh")
        if ps is None:
            print("[FEHLER] Weder powershell noch pwsh gefunden.", flush=True)
            return 1

        defaults = list(EXTRA_DEFAULTS)
        if "--no-bootsel" in raw_args:
            raw_args.remove("--no-bootsel")
            defaults = [d for d in defaults if d.lower() != "-autobootsel"]

        # Arbeitsverzeichnis auf den Repo-/Hub-Root setzen, damit .\backups und .\downloads nicht in tools\ landen
        run_cwd = ps1.parent.parent if ps1.parent.name.lower() == "tools" else ps1.parent

        cmd = [ps, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ps1), "-BoardFilter", BOARD_FILTER, *defaults, *raw_args]
        print(f"[FLASH] {BOARD_FILTER} via {ps1.name} (Ordner: {run_cwd})", flush=True)
        try:
            rc = subprocess.run(cmd, cwd=str(run_cwd)).returncode
            return rc
        except KeyboardInterrupt:
            print("\n[STOP] Abgebrochen.", flush=True)
            rc = 130
            return rc
    finally:
        if do_pause:
            if rc != 0:
                print(f"\n[HINWEIS] Beendet mit Fehlercode {rc}.", flush=True)
            _pause_if_requested(True)


if __name__ == "__main__":
    raise SystemExit(main())
