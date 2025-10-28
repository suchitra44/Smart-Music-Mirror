# config.py
import os

# ===== Spotify API Settings =====
SPOTIFY_CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID", "your_spotify_client_id_here")
SPOTIFY_CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET", "your_spotify_client_secret_here")
SPOTIFY_REDIRECT_URI = "http://localhost:8888/callback"
SPOTIFY_SCOPE = "playlist-read-private playlist-read-collaborative"

# ===== Jamendo API Settings =====
JAMENDO_CLIENT_ID = os.getenv("JAMENDO_CLIENT_ID", "your_jamendo_client_id_here")

# ===== iTunes Settings =====
ITUNES_SEARCH_URL = "https://itunes.apple.com/search"

# ===== Local Paths =====
DOWNLOAD_DIR = os.path.join(os.getcwd(), "downloads")

# Create downloads folder if not exists
if not os.path.exists(DOWNLOAD_DIR):
    os.makedirs(DOWNLOAD_DIR)

# ===== Logging Settings =====
LOG_FILE = os.path.join(os.getcwd(), "log.txt")

# ===== AI Model Settings =====
AI_MODEL_NAME = "all-MiniLM-L6-v2"  # You can change this if using sentence-transformers
