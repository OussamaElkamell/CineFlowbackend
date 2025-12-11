import os
import requests
import logging

# We will use a public testing key or environment variable
TMDB_API_KEY = os.getenv("TMDB_API_KEY", "7baca5d6342f8b5237a34612301c3628") # Placeholder key, often found in tutorials
BASE_URL = "https://api.themoviedb.org/3"
IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w500"

logger = logging.getLogger(__name__)

def _get_headers():
    return {
        "Authorization": f"Bearer {TMDB_API_KEY}",
        "Content-Type": "application/json;charset=utf-8"
    }
    
def _get_params():
    return {"api_key": TMDB_API_KEY}

def get_popular_movies():
    try:
        url = f"{BASE_URL}/movie/popular"
        response = requests.get(url, params=_get_params())
        response.raise_for_status()
        data = response.json()
        
        # Add full image URL
        for movie in data.get("results", []):
            if movie.get("poster_path"):
                movie["poster_url"] = f"{IMAGE_BASE_URL}{movie['poster_path']}"
            if movie.get("backdrop_path"):
                movie["backdrop_url"] = f"{IMAGE_BASE_URL}{movie['backdrop_path']}"
                
        return data  # Returns dict with 'results' list
    except Exception as e:
        logger.error(f"Error fetching popular movies: {e}")
        return {"results": []}

def get_movie_details(movie_id: int):
    try:
        url = f"{BASE_URL}/movie/{movie_id}"
        response = requests.get(url, params=_get_params())
        response.raise_for_status()
        data = response.json()
        
        if data.get("poster_path"):
            data["poster_url"] = f"{IMAGE_BASE_URL}{data['poster_path']}"
        if data.get("backdrop_path"):
            data["backdrop_url"] = f"{IMAGE_BASE_URL}{data['backdrop_path']}"
            
        return data
    except Exception as e:
        logger.error(f"Error fetching movie details: {e}")
        return {}

def search_movies(query: str):
    try:
        url = f"{BASE_URL}/search/movie"
        params = _get_params()
        params["query"] = query
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        return data
    except Exception as e:
        logger.error(f"Error searching movies: {e}")
        return {"results": []}

def get_recommendations(movie_id: int):
    try:
        # First try TMDB's built-in recommendations
        url = f"{BASE_URL}/movie/{movie_id}/recommendations"
        response = requests.get(url, params=_get_params())
        response.raise_for_status()
        data = response.json()
        results = data.get("results", [])
        
        if not results:
             # Fallback to similar movies
            url = f"{BASE_URL}/movie/{movie_id}/similar"
            response = requests.get(url, params=_get_params())
            response.raise_for_status()
            data = response.json()
            results = data.get("results", [])

        for movie in results:
             if movie.get("poster_path"):
                movie["poster_url"] = f"{IMAGE_BASE_URL}{movie['poster_path']}"
        
        return {"results": results}

    except Exception as e:
        logger.error(f"Error fetching recommendations: {e}")
        return {"results": []}
