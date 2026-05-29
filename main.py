"""
Movies CLI application.

Features:
- List movies (shows year and rating)
- Add movie (asks for rating and year)
- Delete movie
- Update movie rating (year stays unchanged)
- Stats (average, median, best, worst)
- Random movie
- Search movie (by title substring)
- Movies sorted by rating
- Generate website
"""

import random
from json import JSONDecodeError
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import urlopen
import json
import os

from storage import movie_storage_sql as storage

OMDB_API_KEY = os.getenv("OMDB_API_KEY")
OMDB_BASE_URL = "http://www.omdbapi.com/"


def fetch_movie_from_api(title):
    """
    Fetch movie data from OMDb API.
    
    Args:
        title: Movie title to search for
        
    Returns:
        dict with keys: title, year, rating, poster
        or None if movie not found or error occurred
    """
    if not OMDB_API_KEY:
        print("Error: OMDB_API_KEY environment variable is not set.")
        print("Please set your OMDb API key before adding movies.")
        return None

    try:
        params = urlencode({
            'apikey': OMDB_API_KEY,
            't': title
        })
        url = f"{OMDB_BASE_URL}?{params}"
        
        with urlopen(url, timeout=10) as response:
            data = json.loads(response.read().decode())
            
        # Check if movie was found
        if data.get('Response') == 'False':
            print(f"Error: {data.get('Error', 'Movie not found')}")
            return None
            
        # Extract required fields
        movie_title = data.get('Title')
        year_str = data.get('Year', 'N/A')
        rating_str = data.get('imdbRating', 'N/A')
        poster = data.get('Poster', 'N/A')
        
        # Parse year (handle cases like "2010" or "2010-2015")
        try:
            year = int(year_str.split('–')[0].split('-')[0])
        except (ValueError, AttributeError):
            print(f"Error: Invalid year format: {year_str}")
            return None
            
        # Parse rating
        try:
            rating = float(rating_str)
        except (ValueError, TypeError):
            print(f"Error: Invalid rating format: {rating_str}")
            return None
            
        return {
            'title': movie_title,
            'year': year,
            'rating': rating,
            'poster': poster
        }
        
    except URLError as e:
        print(f"Error: Cannot connect to OMDb API. "
              f"Please check your internet connection.")
        print(f"Details: {e}")
        return None
    except JSONDecodeError as e:
        print(f"Error: Invalid response from API.")
        print(f"Details: {e}")
        return None
    except Exception as e:
        print(f"Error: An unexpected error occurred: {e}")
        return None


def generate_movie_html(title, year, poster):
    """
    Generate HTML for a single movie item.
    
    Args:
        title: Movie title
        year: Movie year
        poster: Poster URL
        
    Returns:
        HTML string for one movie
    """
    return f'''            <li>
                <div class="movie">
                    <img class="movie-poster"
                         src="{poster}"/>
                    <div class="movie-title">{title}</div>
                    <div class="movie-year">{year}</div>
                </div>
            </li>
'''


def generate_website(movies):
    """
    Generate a static HTML website from the movie database.
    Creates an index.html file based on the template.
    """
    if not movies:
        print("\nNo movies available to generate website.")
        return
    
    # Read template file
    template_path = os.path.join('static', 'templates', 'index_template.html')
    
    try:
        with open(template_path, 'r', encoding='utf-8') as f:
            template = f.read()
    except FileNotFoundError:
        print(f"Error: Template file not found at {template_path}")
        return
    except Exception as e:
        print(f"Error reading template file: {e}")
        return
    
    # Generate movie grid HTML
    movie_grid_html = ""
    for title, info in movies.items():
        movie_grid_html += generate_movie_html(
            title,
            info['year'],
            info['poster']
        )
    
    # Replace placeholders
    html_content = template.replace('__TEMPLATE_TITLE__', 'My Movie Collection')
    html_content = html_content.replace('__TEMPLATE_MOVIE_GRID__', movie_grid_html)
    
    # Write the generated HTML to file
    output_path = os.path.join('static', 'generated', 'index.html')
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print("\nWebsite was generated successfully.")
    except Exception as e:
        print(f"Error writing HTML file: {e}")


def command_list_movies():
    """Retrieve and display all movies from the database."""
    movies = storage.list_movies()
    print(f"{len(movies)} movies in total")
    for movie, data in movies.items():
        print(f"{movie} ({data['year']}): {data['rating']}")


def sorted_scores(movies):
    """
    Print movies sorted by rating (highest to lowest).
    """
    if not movies:
        print("\nNo movies available.")
        return

    print()
    sorted_items = sorted(
        movies.items(),
        key=lambda item: item[1]["rating"],
        reverse=True
    )

    for title, info in sorted_items:
        print(f"{title} ({info['year']}): {info['rating']:.1f}")


def search_movie(movies):
    """
    Search for movies whose titles contain a given substring.
    """
    if not movies:
        print("\nNo movies available.")
        return

    search_text = input("\nEnter part of a movie title: ").lower().strip()

    if search_text == "":
        print("Search text cannot be empty.")
        return

    matches = []

    for title, info in movies.items():
        if search_text in title.lower():
            matches.append((title, info))

    if len(matches) == 0:
        print("No movies found.")
    else:
        for title, info in matches:
            print(f"{title} ({info['year']}): {info['rating']:.1f}")


def random_movie(movies):
    """
    Print a random movie from the database.
    """
    if not movies:
        print("\nNo movies available.")
        return

    title = random.choice(list(movies.keys()))
    info = movies[title]
    print(f"\nRandom movie: {title} ({info['year']}): {info['rating']:.1f}")


def stats(movies):
    """
    Print statistics about movie ratings: average, median, best, worst.
    """
    if not movies:
        print("\nNo movies available.")
        return

    ratings = [info["rating"] for info in movies.values()]

    average = sum(ratings) / len(ratings)
    print(f"\nThe average score is: {average:.2f}")

    ratings_sorted = sorted(ratings)
    n = len(ratings_sorted)
    middle = n // 2

    if n % 2 == 1:
        median = ratings_sorted[middle]
    else:
        median = (ratings_sorted[middle - 1] + ratings_sorted[middle]) / 2

    print(f"Median score is: {median:.2f}")

    best_title, best_info = max(
        movies.items(),
        key=lambda item: item[1]["rating"]
    )
    print(
        f"Best Movie: {best_title} ({best_info['year']}): "
        f"{best_info['rating']:.1f}"
    )

    worst_title, worst_info = min(
        movies.items(),
        key=lambda item: item[1]["rating"]
    )
    print(
        f"Worst Movie: {worst_title} ({worst_info['year']}): "
        f"{worst_info['rating']:.1f}"
    )


def update_movie(movies):
    """
    Update the rating of an existing movie. Year is not changed.
    """
    while True:
        movie_name = input("\nEnter a movie: ").strip()

        if movie_name == "":
            print("Movie name cannot be empty.")
            continue

        if movie_name not in movies:
            print("Movie not found.")
            return
        break

    while True:
        try:
            new_score = float(
                input("Enter the new movie score 1.0 - 10.0: ")
            )
        except ValueError:
            print("Invalid input.")
            continue

        if not 1.0 <= new_score <= 10.0:
            print("Score must be between 1.0 and 10.0.")
            continue
        break

    storage.update_movie(movie_name, new_score)

    print(
        f"{movie_name} was updated "
        f"with a score of {new_score}."
    )


def delete_movie(movies):
    """
    Delete a movie from the database by title.
    """
    movie_name = input("\nEnter a movie: ").strip()

    if movie_name == "":
        print("Movie name cannot be empty.")
        return

    if movie_name in movies:
        storage.delete_movie(movie_name)
    else:
        print("Movie not found.")


def add_movie(movies):
    """
    Add a new movie to the database using OMDb API.
    Only asks for the movie title and fetches all other data from the API.
    """
    while True:
        movie_name = input("\nEnter movie title: ").strip()

        if movie_name == "":
            print("Movie name cannot be empty.")
            continue
        break

    print(f"Fetching movie data for '{movie_name}' from OMDb API...")
    
    movie_data = fetch_movie_from_api(movie_name)
    
    if movie_data is None:
        print("Failed to add movie. Please try again.")
        return
    
    # Check if movie already exists in database
    if movie_data['title'] in movies:
        print(f"Movie '{movie_data['title']}' already exists in the database!")
        return
    
    # Display fetched information
    print(f"\nMovie found:")
    print(f"  Title: {movie_data['title']}")
    print(f"  Year: {movie_data['year']}")
    print(f"  Rating: {movie_data['rating']}")
    print(f"  Poster: {movie_data['poster']}")
    
    # Add to database
    storage.add_movie(
        movie_data['title'],
        movie_data['year'],
        movie_data['rating'],
        movie_data['poster']
    )


def print_movies(movies):
    """
    Print all movies with year and rating.
    """
    if not movies:
        print("\nNo movies found.")
        return

    for title, info in movies.items():
        print(f"{title} ({info['year']}): {info['rating']:.1f}")


def menu(movies):
    """
    Run the main menu loop.
    """
    while True:
        movies = storage.list_movies()
        user_choice = input(
            "\n********** My Movies Database **********\n"
            "Menu:\n"
            "0. Exit\n"
            "1. List movies\n"
            "2. Add movie\n"
            "3. Delete movie\n"
            "4. Update movie\n"
            "5. Stats\n"
            "6. Random movie\n"
            "7. Search movie\n"
            "8. Movies sorted by rating\n"
            "9. Generate website\n"
            "\n"
            "Enter choice (0-9): "
        )

        if user_choice == "1":
            print(f"\n{len(movies)} movies in total")
            print_movies(movies)
            input("\nPress ENTER to continue.")

        elif user_choice == "2":
            add_movie(movies)
            input("\nPress ENTER to continue.")

        elif user_choice == "3":
            delete_movie(movies)
            input("\nPress ENTER to continue.")

        elif user_choice == "4":
            update_movie(movies)
            input("\nPress ENTER to continue.")

        elif user_choice == "5":
            stats(movies)
            input("\nPress ENTER to continue.")

        elif user_choice == "6":
            random_movie(movies)
            input("\nPress ENTER to continue.")

        elif user_choice == "7":
            search_movie(movies)
            input("\nPress ENTER to continue.")

        elif user_choice == "8":
            sorted_scores(movies)
            input("\nPress ENTER to continue.")

        elif user_choice == "9":
            generate_website(movies)
            input("\nPress ENTER to continue.")

        elif user_choice == "0":
            print("Bye bye")
            break

        else:
            print("Invalid choice. Please try again.")
            input("\nPress ENTER to continue...")


def main():
    """
    Load movies from SQL storage and start the menu.
    """
    movies = storage.list_movies()
    menu(movies)


if __name__ == "__main__":
    main()


