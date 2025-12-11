from fastapi import APIRouter
from backend.app.services import tmdb

router = APIRouter()

@router.get("/movies/popular")
def get_popular_movies():
    return tmdb.get_popular_movies()

@router.get("/movies/{movie_id}")
def get_movie_details(movie_id: int):
    return tmdb.get_movie_details(movie_id)

@router.get("/movies/{movie_id}/recommendations")
def get_recommendations(movie_id: int):
    return tmdb.get_recommendations(movie_id)

@router.get("/search")
def search_movies(query: str):
    return tmdb.search_movies(query)
