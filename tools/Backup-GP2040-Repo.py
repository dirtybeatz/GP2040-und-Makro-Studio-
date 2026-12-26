#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import argparse
import datetime as dt
import os
import shutil
import subprocess
import zipfile
from pathlib import Path

DEFAULT_BACKUP_DIR_NAME = "backups"
EXCLUDE_DIRS = {".git", "__pycache__", "node_modules", "build", "dist", ".venv", "venv"}
EXCLUDE_EXTS = {".pyc", ".pyo"}
EXCLUDE_NAMES = {".DS_Store", "Thumbs.db"}


def find_repo_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / ".git").exists():
            return candidate
    # Fallback: wenn Datei in tools/ liegt, eine Ebene höher sichern
    if start.name.lower() == "tools" and (start.parent / "gp2040-hub.html").is_file():
        return start.parent
    return start


def main() -> int:
    parser = argparse.ArgumentParser(description="Erstellt ein lokales Backup des GP2040-CE Repositories")
    parser.add_argument("--out", default=None, help="Zielordner (Standard: <repo>/backups)")
    parser.add_argument("--include-git", action="store_true", help=".git-Ordner mit ins ZIP packen")
    parser.add_argument("--bundle", action="store_true", help="Zusätzlich git bundle (--all) erstellen")
    args = parser.parse_args()

    repo_root = find_repo_root(Path(__file__).resolve().parent)
    out_dir = Path(args.out).resolve() if args.out else (repo_root / DEFAULT_BACKUP_DIR_NAME).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    stamp = dt.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    base_name = f"{repo_root.name}_{stamp}"
    zip_path = out_dir / f"{base_name}.zip"

    excludes = set(EXCLUDE_DIRS)
    if args.include_git:
        excludes.discard(".git")

    file_count = 0
    print(f"[BACKUP] Quelle : {repo_root}", flush=True)
    print(f"[BACKUP] Ziel   : {zip_path}", flush=True)

    try:
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
            for root, dirs, files in os.walk(repo_root):
                root_path = Path(root).resolve()
                dirs[:] = [
                    d for d in dirs
                    if d not in excludes and (root_path / d).resolve() != out_dir
                ]
                for fname in files:
                    if fname in EXCLUDE_NAMES or Path(fname).suffix.lower() in EXCLUDE_EXTS:
                        continue
                    fpath = root_path / fname
                    if fpath.resolve() == zip_path:
                        continue
                    arcname = fpath.relative_to(repo_root).as_posix()
                    zf.write(fpath, arcname)
                    file_count += 1
    except KeyboardInterrupt:
        if zip_path.exists():
            zip_path.unlink()
        print("\n[STOP] Backup abgebrochen, unvollständiges ZIP gelöscht.", flush=True)
        return 130

    size_mb = zip_path.stat().st_size / (1024 * 1024)
    print(f"[OK] {file_count} Dateien gesichert ({size_mb:.2f} MB).", flush=True)

    if args.bundle:
        git = shutil.which("git")
        if not git or not (repo_root / ".git").exists():
            print("[WARN] --bundle übersprungen (kein git oder kein .git-Ordner gefunden).", flush=True)
        else:
            bundle_path = out_dir / f"{base_name}.bundle"
            res = subprocess.run([git, "bundle", "create", str(bundle_path), "--all"], cwd=str(repo_root))
            if res.returncode == 0:
                b_mb = bundle_path.stat().st_size / (1024 * 1024)
                print(f"[OK] Git-Bundle erstellt: {bundle_path.name} ({b_mb:.2f} MB).", flush=True)
            else:
                print(f"[FEHLER] git bundle fehlgeschlagen (Code {res.returncode}).", flush=True)
                return res.returncode

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
