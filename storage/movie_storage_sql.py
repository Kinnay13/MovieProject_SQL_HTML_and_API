"""SQL storage backend for the movies CLI."""

from sqlalchemy import create_engine, text
import os

# Define the database URL - use relative path to data directory
# Get the directory where this file is located
current_dir = os.path.dirname(os.path.abspath(__file__))
# Go up one level to project root, then into data folder
project_root = os.path.dirname(current_dir)
db_path = os.path.join(project_root, 'data', 'movies.db')

DB_URL = f"sqlite:///{db_path}"

# Create the engine
engine = create_engine(DB_URL, echo=True)

def init_db():
    """Create and migrate the movies table."""
    with engine.connect() as connection:
        connection.execute(text("""
            CREATE TABLE IF NOT EXISTS movies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT UNIQUE NOT NULL,
                year INTEGER NOT NULL,
                rating REAL NOT NULL,
                poster TEXT NOT NULL
            )
        """))

        columns_result = connection.execute(text("PRAGMA table_info(movies)"))
        columns = [row[1] for row in columns_result.fetchall()]

        if "poster" not in columns:
            connection.execute(
                text(
                    "ALTER TABLE movies "
                    "ADD COLUMN poster TEXT NOT NULL DEFAULT ''"
                )
            )
            connection.execute(
                text("DELETE FROM movies WHERE poster = '' OR poster IS NULL")
            )

        connection.commit()


init_db()

def list_movies():
    """Retrieve all movies from the database."""
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT title, year, rating, poster FROM movies")
        )
        movies = result.fetchall()

    return {
        row[0]: {"year": row[1], "rating": row[2], "poster": row[3]}
        for row in movies
    }


def add_movie(title, year, rating, poster):
    """Add a new movie to the database."""
    with engine.connect() as connection:
        try:
            connection.execute(
                text(
                    "INSERT INTO movies (title, year, rating, poster) "
                    "VALUES (:title, :year, :rating, :poster)"
                ),
                {
                    "title": title,
                    "year": year,
                    "rating": rating,
                    "poster": poster
                }
            )
            connection.commit()
            print(f"Movie '{title}' added successfully.")
        except Exception as e:
            print(f"Error: {e}")


def delete_movie(title):
    """Delete a movie from the database."""
    with engine.connect() as connection:
        result = connection.execute(
            text("DELETE FROM movies WHERE title = :title"),
            {"title": title}
        )
        connection.commit()

    if result.rowcount == 0:
        print(f"Movie '{title}' not found.")
    else:
        print(f"Movie '{title}' deleted successfully.")


def update_movie(title, rating):
    """Update a movie's rating in the database."""
    with engine.connect() as connection:
        result = connection.execute(
            text("UPDATE movies SET rating = :rating WHERE title = :title"),
            {"title": title, "rating": rating}
        )
        connection.commit()

    if result.rowcount == 0:
        print(f"Movie '{title}' not found.")
    else:
        print(f"Movie '{title}' updated successfully.")
