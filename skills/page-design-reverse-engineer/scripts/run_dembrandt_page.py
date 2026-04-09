#!/usr/bin/env python3
"""
Run Dembrandt against one page and preserve output artifacts.

Usage:
    python run_dembrandt_page.py "https://example.com/products/item" --out "./analysis/item"
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run page-scoped Dembrandt extraction.")
    parser.add_argument("url", help="Target public URL to analyze")
    parser.add_argument("--out", required=True, help="Directory for artifacts and logs")
    parser.add_argument("--pages", default="1", help="Number of pages to analyze, default 1")
    parser.add_argument("--timeout", type=int, default=480, help="Timeout in seconds")
    parser.add_argument("--dark-mode", action="store_true", help="Ask Dembrandt to extract dark mode")
    parser.add_argument("--mobile", action="store_true", help="Ask Dembrandt to extract mobile viewport")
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
        str(args.pages),
        "--screenshot",
        str(out_dir / "page-preview.png"),
    ]
    if args.dark_mode:
        command.append("--dark-mode")
    if args.mobile:
        command.append("--mobile")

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
    write_text(
        out_dir / "run.json",
        json.dumps(
            {
                "url": args.url,
                "returncode": result.returncode,
                "command": command,
                "cwd": str(out_dir),
            },
            indent=2,
        ),
    )

    stdout = (result.stdout or "").strip()
    if stdout:
        try:
            parsed = json.loads(stdout)
        except json.JSONDecodeError:
            parsed = None
        if parsed is not None:
            write_text(out_dir / "dembrandt-page.json", json.dumps(parsed, indent=2))

    if result.returncode == 0:
        print(f"[OK] Dembrandt page extraction finished. Review artifacts in {out_dir}")
    else:
        print(f"[WARN] Dembrandt exited with code {result.returncode}. Review logs in {out_dir}")
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
