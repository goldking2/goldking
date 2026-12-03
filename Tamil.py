#!/usr/bin/env python3
"""Fetch an authorized M3U source and save a validated local playlist."""
import os
import sys
from pathlib import Path
import requests

SOURCE_URL = os.environ.get("SOURCE_M3U_URL", "").strip()
OUTPUT_FILE = Path("Tamil.m3u")
TIMEOUT_SECONDS = 30
MAX_BYTES = 50 * 1024 * 1024  # 50 MB safety limit

def main() -> int:
    if not SOURCE_URL:
        print("ERROR: Set SOURCE_M3U_URL in the environment / GitHub Actions Variables.")
        return 2

    try:
        response = requests.get(
            SOURCE_URL,
            timeout=TIMEOUT_SECONDS,
            headers={"User-Agent": "Tamil-M3U-AutoUpdater/1.0"},
        )
        response.raise_for_status()

        content = response.content
        if len(content) > MAX_BYTES:
            raise ValueError("Source playlist exceeds the 50 MB safety limit.")

        # Accept UTF-8 BOM and normalize line endings.
        text = content.decode("utf-8-sig", errors="replace").replace("\r\n", "\n").replace("\r", "\n")
        lines = [line.strip() for line in text.split("\n") if line.strip()]

        if not lines or not lines[0].startswith("#EXTM3U"):
            raise ValueError("The URL did not return a valid M3U playlist (#EXTM3U header missing).")
        if not any(line.startswith("#EXTINF:") for line in lines):
            raise ValueError("No #EXTINF channel entries were found; refusing to replace the existing playlist.")

        # Keep the source playlist content intact apart from line-ending cleanup.
        validated_text = "\n".join(lines) + "\n"
        OUTPUT_FILE.write_text(validated_text, encoding="utf-8")
        channel_count = sum(line.startswith("#EXTINF:") for line in lines)
        print(f"Updated {OUTPUT_FILE} successfully; found {channel_count} channel entries.")
        return 0

    except (requests.RequestException, UnicodeError, ValueError) as exc:
        print(f"ERROR: Playlist update failed: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
