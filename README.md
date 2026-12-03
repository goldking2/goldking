# Tamil M3U Auto Update

This repository fetches an M3U playlist from a source URL you are authorized to use,
validates it, and commits `Tamil.m3u` every 3 hours.

## Files
- `scripts/update_playlist.py` — fetches and validates the source playlist.
- `.github/workflows/update-tamil.yml` — scheduled GitHub Actions workflow.
- `Tamil.m3u` — generated after the first successful run.

## GitHub setup
1. Create a GitHub repository and upload these files, keeping the folder paths unchanged.
2. Open **Settings → Secrets and variables → Actions → Variables**.
3. Select **New repository variable**:
   - Name: `SOURCE_M3U_URL`
   - Value: `https://df6d.short.gy/xyztamvv.m3u`
4. Save the variable.
5. Open **Actions**, enable workflows if GitHub asks, then run **Update Tamil M3U Playlist → Run workflow** once.
6. After a successful run, open `Tamil.m3u` and select **Raw**. Copy that URL into OTT Navigator.

The schedule `0 */3 * * *` runs every 3 hours in UTC. GitHub Actions may delay scheduled jobs.

## Important
- The supplied short link could not be fetched during project preparation, so the source URL and playlist contents have not been verified.
- The workflow will stop rather than overwrite `Tamil.m3u` if the source is unavailable or does not contain a valid `#EXTM3U` header and `#EXTINF` entries.
- Use only playlist sources and streams you are authorized to access and redistribute. A public GitHub repository makes its generated playlist publicly accessible; use a private repository if you do not have redistribution rights.
