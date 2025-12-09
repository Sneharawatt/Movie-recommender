# Configuration file for Movie Recommender System
# Copy this file to config_local.py and update with your settings

# TMDB API Configuration
# Get your API key from: https://www.themoviedb.org/settings/api
TMDB_API_KEY = "your_tmdb_api_key_here"

# Application Settings
APP_TITLE = "Movie Recommender System"
APP_ICON = "🎬"
APP_LAYOUT = "wide"

# Model Settings
MODEL_PATH = "model/"
MOVIES_FILE = "movies_list.pkl"
SIMILARITY_FILE = "similarity.pkl"

# Data Settings
DATA_PATH = "data/"
MOVIES_CSV = "tmdb_5000_movies.csv"
CREDITS_CSV = "tmdb_5000_credits.csv"

# Recommendation Settings
NUM_RECOMMENDATIONS = 5
SIMILARITY_THRESHOLD = 0.1

# UI Settings
POSTER_SIZE = "w500"  # TMDB poster size: w92, w154, w185, w342, w500, w780, original
