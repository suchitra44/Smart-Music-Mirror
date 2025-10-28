# matcher.py
"""
Robust matcher: uses RapidFuzz if available, otherwise falls back to difflib.
Returns best candidate or None.
"""
try:
    from rapidfuzz import fuzz
    _USE_RAPIDFUZZ = True
except Exception:
    import difflib
    _USE_RAPIDFUZZ = False

def _score_with_rapidfuzz(a, b):
    return fuzz.token_set_ratio(a, b)

def _score_with_difflib(a, b):
    # difflib ratio returns 0..1, we convert to 0..100
    return difflib.SequenceMatcher(None, a, b).ratio() * 100

def _name_score(a, b):
    a, b = (a or "").lower(), (b or "").lower()
    if _USE_RAPIDFUZZ:
        return _score_with_rapidfuzz(a, b)
    else:
        return _score_with_difflib(a, b)

def calculate_similarity(spotify_track, candidate):
    spotify_name = spotify_track.get('name', '')
    spotify_artist = spotify_track.get('artist', '')
    candidate_name = candidate.get('name', '')
    candidate_artist = candidate.get('artist', '')

    name_score = _name_score(spotify_name, candidate_name)
    artist_score = _name_score(spotify_artist, candidate_artist)
    total_score = (0.7 * name_score) + (0.3 * artist_score)
    return total_score

def rank_candidates(spotify_track, candidates, threshold=70):
    if not candidates:
        print(f"[Matcher] No candidates for '{spotify_track.get('name')}'")
        return None

    scored = []
    for c in candidates:
        score = calculate_similarity(spotify_track, c)
        scored.append((c, score))
    scored.sort(key=lambda x: x[1], reverse=True)

    best_candidate, best_score = scored[0]
    print(f"[Matcher] Best match: {best_candidate.get('name')} ({best_score:.1f}%)")
    if best_score >= threshold:
        return best_candidate
    else:
        print(f"[Matcher] No match >= {threshold}% for '{spotify_track.get('name')}'")
        return None

# simple test
if __name__ == "__main__":
    spotify_track = {'name': 'Shape of You', 'artist': 'Ed Sheeran'}
    candidates = [
        {'name': 'Shape of You (Cover)', 'artist': 'Ed Sheeran Tribute'},
        {'name': 'Shape of U', 'artist': 'John Smith'},
        {'name': 'Perfect', 'artist': 'Ed Sheeran'},
    ]
    print(rank_candidates(spotify_track, candidates))
