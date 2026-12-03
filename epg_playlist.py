
import os
import requests
from datetime import datetime, timezone

SOURCE_URL = os.getenv("SOURCE_M3U_URL", "https://rb.gy/hspor2")

EPG_URLS = [
    "https://kliv.in/jiotv-epg",
    "https://s.id/AIO-epg",
    "https://iptv-epg.org/files/epg-ediaokgxtk.xml.gz"
]

OUTPUT_FILE = "AirtelTV_Tamil.m3u"

def main():
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(
        SOURCE_URL,
        headers=headers,
        timeout=60,
        allow_redirects=True
    )
    response.raise_for_status()

    content = response.text.lstrip("\ufeff")

    if not content.lstrip().startswith("#EXTM3U"):
        raise ValueError(
            "Source URL does not return a valid M3U playlist"
        )

    lines = content.splitlines()
    first_line = lines[0].strip()

    epg_header = ' x-tvg-url="' + ",".join(EPG_URLS) + '"'

    if "x-tvg-url=" in first_line:
        import re
        first_line = re.sub(
            r'x-tvg-url="[^"]*"',
            epg_header.strip(),
            first_line
        )
    else:
        first_line += epg_header

    lines[0] = first_line

    playlist = "\n".join(lines).strip() + "\n"

    if "#EXTINF" not in playlist:
        raise ValueError("No channels found in source playlist")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write(playlist)

    print("Playlist updated successfully")
    print("Update time:", datetime.now(timezone.utc).isoformat())
    print("Output:", OUTPUT_FILE)

if __name__ == "__main__":
    main()
