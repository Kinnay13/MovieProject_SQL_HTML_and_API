"""Storage package for movie data management."""

from .movie_storage_sql import (
    list_movies,
    add_movie,
    delete_movie,
    update_movie,
    init_db
)

__all__ = [
    'list_movies',
    'add_movie',
    'delete_movie',
    'update_movie',
    'init_db'
]