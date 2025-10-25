from spotify_fetcher import get_playlist_tracks
from jamendo_search import search_jamendo
from itunes_search import search_itunes
from matcher import rank_candidates
from downloader import download_track

def main():
    playlist_url = input("Enter your playlist URL: ")

    spotify_tracks = get_playlist_tracks(playlist_url)

    for track in spotify_tracks:
        print(f"Processing: {track[name]} by {track[artist]}")

        jamendo_candidates = search_jamendo(track[name], track[artist])
        itunes_Candidates = search_itunes(track[name], track[artist])

        

    