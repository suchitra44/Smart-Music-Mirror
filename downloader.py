# downloader.py
import os
import requests
from config import DOWNLOAD_DIR

def download_track(candidate):
    """
    Downloads the given track candidate.
    Returns local file path or None if download fails.
    """
    track_name = candidate.get('name', 'unknown')
    artist_name = candidate.get('artist', 'unknown')
    url = candidate.get('url')

    if not url:
        print(f"[Downloader] No URL found for {track_name} - {artist_name}")
        return None

    # Clean filename
    safe_name = f"{track_name} - {artist_name}".replace("/", "_").replace("\\", "_")
    file_path = os.path.join(DOWNLOAD_DIR, f"{safe_name}.mp3")

    try:
        print(f"[Downloader] Downloading {track_name} by {artist_name}...")
        response = requests.get(url, stream=True)
        response.raise_for_status()

        with open(file_path, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)

        print(f"[Downloader] Saved to {file_path}")
        return file_path

    except requests.exceptions.RequestException as e:
        print(f"[Downloader] Failed: {e}")
        return None
