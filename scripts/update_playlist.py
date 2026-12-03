
import os
import requests
from pathlib import Path

URL = os.environ.get("SOURCE_M3U_URL", "").strip()

if not URL:
    raise SystemExit("SOURCE_M3U_URL is missing")

response = requests.get(URL, timeout=30)
response.raise_for_status()

content = response.content.decode("utf-8-sig", errors="replace")
lines = [x.strip() for x in content.splitlines() if x.strip()]

if not lines or not lines[0].startswith("#EXTM3U"):
    raise SystemExit("Invalid M3U source")

if not any(x.startswith("#EXTINF:") for x in lines):
    raise SystemExit("No channel entries found")

Path("Tamil.m3u").write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8"
)

print("Tamil M3U updated successfully")
