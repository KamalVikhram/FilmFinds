import os
import requests

TMDB_BEARER_TOKEN = os.getenv("TMDB_API_KEY")

TMDB_IMAGE_ENDPOINT = "https://api.themoviedb.org/3/movie/{}/images?include_image_language=en-US&language=english"
IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w342"

poster_cache = {}

def get_poster_url(tmdb_id):
    if not tmdb_id or tmdb_id == "nan":
        return None

    # Check cache
    if tmdb_id in poster_cache:
        return poster_cache[tmdb_id]

    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {TMDB_BEARER_TOKEN}"
    }

    try:
        url = TMDB_IMAGE_ENDPOINT.format(tmdb_id)
        response = requests.get(url, headers=headers).json()

        posters = response.get("posters", [])
        if posters:
            poster_path = posters[0].get("file_path")
            if poster_path:
                poster_url = IMAGE_BASE_URL + poster_path
                poster_cache[tmdb_id] = poster_url
                return poster_url

    except Exception as e:
        print("TMDB Error:", e)
        return None

    return None
