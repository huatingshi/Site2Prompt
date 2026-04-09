#!/usr/bin/env python3
"""
Run Dembrandt against a target URL and preserve all output artifacts.

Usage:
    python run_dembrandt.py "https://example.com" --out "./analysis/example"
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run Dembrandt and capture artifacts.")
    parser.add_argument("url", help="Target public URL to analyze")
    parser.add_argument(
        "--out",
        required=True,
        help="Directory where Dembrandt artifacts and logs should be stored",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=600,
        help="Timeout in seconds for the Dembrandt run (default: 600)",
    )
    return parser.parse_args()


def write_text(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")


def main() -> int:
    args = parse_args()
    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    npx_path = shutil.which("npx")
    if not npx_path:
        write_text(out_dir / "error.txt", "npx was not found on PATH.")
        print(f"[ERROR] npx not found. See {out_dir / 'error.txt'}")
        return 127

    command = [
        npx_path,
        "dembrandt@latest",
        args.url,
        "--json-only",
        "--save-output",
        "--raw-colors",
        "--pages",
        "5",
        "--screenshot",
        str(out_dir / "preview.png"),
    ]
    write_text(out_dir / "command.txt", " ".join(command))

    try:
        result = subprocess.run(
            command,
            cwd=out_dir,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=args.timeout,
            check=False,
        )
    except subprocess.TimeoutExpired:
        write_text(out_dir / "error.txt", f"Dembrandt timed out after {args.timeout} seconds.")
        print(f"[ERROR] Dembrandt timed out. Artifacts preserved in {out_dir}")
        return 124
    except OSError as exc:
        write_text(out_dir / "error.txt", str(exc))
        print(f"[ERROR] Failed to start Dembrandt: {exc}")
        return 1

    write_text(out_dir / "stdout.txt", result.stdout or "")
    write_text(out_dir / "stderr.txt", result.stderr or "")

    metadata = {
        "url": args.url,
        "returncode": result.returncode,
        "command": command,
        "cwd": str(out_dir),
    }
    write_text(out_dir / "run.json", json.dumps(metadata, indent=2))

    stdout = (result.stdout or "").strip()
    if stdout:
        try:
            parsed = json.loads(stdout)
        except json.JSONDecodeError:
            parsed = None
        if parsed is not None:
            write_text(out_dir / "dembrandt.json", json.dumps(parsed, indent=2))

    if result.returncode == 0:
        print(f"[OK] Dembrandt finished. Review artifacts in {out_dir}")
    else:
        print(
            f"[WARN] Dembrandt exited with code {result.returncode}. "
            f"Review stdout.txt and stderr.txt in {out_dir}"
        )
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
