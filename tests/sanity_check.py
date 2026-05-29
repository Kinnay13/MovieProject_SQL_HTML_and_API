import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from storage.movie_storage_sql import add_movie, list_movies, delete_movie, update_movie

TEST_MOVIE = "Inception"
TEST_POSTER = "https://example.com/inception.jpg"

# Ensure the test can be run repeatedly.
delete_movie(TEST_MOVIE)

# Test adding a movie
add_movie(TEST_MOVIE, 2010, 8.8, TEST_POSTER)

# Test listing movies
movies = list_movies()
print(movies)

# Test updating a movie's rating
update_movie(TEST_MOVIE, 9.0)
print(list_movies())

# Test deleting a movie
delete_movie(TEST_MOVIE)
print(list_movies())  # Should be empty if it was the only movie
