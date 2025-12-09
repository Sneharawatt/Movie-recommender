import streamlit as st
import pickle
import pandas as pd
import requests
import os

# Load environment variables for API key
API_KEY = os.getenv("TMDB_API_KEY", "eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiI5YzY1ZTYyMGRiYzFhMjQyYWNiNDliZDI1OWFjMjA3MSIsIm5iZiI6MTcyMTYyMDY0Ny4xMTYsInN1YiI6IjY2OWRkOGE3ZWY3ZjkzNDk4MmUxZTZjNyIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.lA82B7_HcyNmE34UzenlSt7jas2Jv8TlAWF_pF_wv38")

def movieDetails(movie_id):
    """Fetch movie details from TMDB API"""
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?language=en-US"
    
    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }
    
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Error fetching movie details: {response.status_code}")
            return None
    except Exception as e:
        st.error(f"Error: {e}")
        return None

def recommend(movie):
    """Generate movie recommendations based on similarity"""
    try:
        movie_index = movies[movies['title'] == movie].index[0]
        distances = similarity[movie_index]
        movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
        
        recommended_movies = []
        for i in movie_list:
            recommended_movies.append(movies.iloc[i[0]].movie_id)
        return recommended_movies
    except IndexError:
        st.error("Movie not found in database")
        return []
    except Exception as e:
        st.error(f"Error generating recommendations: {e}")
        return []

# Page configuration
st.set_page_config(
    page_title="Movie Recommender System",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #FF6B6B;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    .movie-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 15px;
        margin: 0.5rem 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .recommendation-section {
        background: rgba(255,255,255,0.1);
        padding: 2rem;
        border-radius: 20px;
        margin: 2rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Main header
st.markdown('<h1 class="main-header">🎬 Movie Recommender System</h1>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("📚 About")
    st.markdown("""
    This system uses **content-based filtering** to recommend movies based on:
    - **Genres** - Movie categories and themes
    - **Keywords** - Important plot elements
    - **Cast & Crew** - Actors and directors
    - **Overview** - Movie descriptions
    
    The more similar these features are, the better the recommendation!
    """)
    
    st.header("🔧 Settings")
    st.markdown("""
    - **API Key**: Configure your TMDB API key
    - **Model**: Uses pre-trained similarity matrix
    - **Dataset**: 5,000 movies from TMDB
    """)

# Load the model and data
try:
    with st.spinner("Loading movie database..."):
        movies_dict = pickle.load(open('model/movies_list.pkl', 'rb'))
        movies = pd.DataFrame(movies_dict)
        similarity = pickle.load(open('model/similarity.pkl', 'rb'))
    st.success("✅ Database loaded successfully!")
except Exception as e:
    st.error(f"❌ Error loading database: {e}")
    st.stop()

# Main content area
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.markdown("### 🎯 Select a Movie")
    selected_movie_name = st.selectbox(
        'Choose a movie you like:',
        movies['title'].values,
        help="Type to search for a specific movie"
    )
    
    if st.button('🚀 Get Recommendations', type="primary", use_container_width=True):
        if selected_movie_name:
            with st.spinner("Generating recommendations..."):
                recommendations = recommend(selected_movie_name)
            
            if recommendations:
                st.markdown('<div class="recommendation-section">', unsafe_allow_html=True)
                st.markdown("### ✨ Recommended Movies")
                
                # Display recommendations in a grid
                cols = st.columns(5)
                
                for i, movie_id in enumerate(recommendations):
                    details = movieDetails(movie_id)
                    
                    if details:
                        with cols[i]:
                            st.markdown('<div class="movie-card">', unsafe_allow_html=True)
                            
                            # Movie poster
                            poster_url = f"https://image.tmdb.org/t/p/w500{details['poster_path']}" if details.get('poster_path') else None
                            if poster_url:
                                st.image(poster_url, use_column_width=True)
                            else:
                                st.image("https://via.placeholder.com/300x450?text=No+Poster", use_column_width=True)
                            
                            # Movie title
                            st.markdown(f"**{details['title']}**")
                            
                            # Release year
                            if details.get('release_date'):
                                year = details['release_date'][:4]
                                st.caption(f"📅 {year}")
                            
                            # Rating
                            if details.get('vote_average'):
                                rating = details['vote_average']
                                st.caption(f"⭐ {rating}/10")
                            
                            # More info link
                            movie_page_url = f"https://www.themoviedb.org/movie/{movie_id}"
                            st.markdown(f"[🔗 More Info]({movie_page_url})")
                            
                            st.markdown('</div>', unsafe_allow_html=True)
                
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Additional information
                st.info("💡 **Tip**: Click on 'More Info' to learn more about each recommended movie on TMDB!")
            else:
                st.warning("No recommendations found. Please try another movie.")
        else:
            st.warning("Please select a movie first!")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>🎬 Built with Streamlit • Powered by TMDB API • Machine Learning Magic ✨</p>
    <p>Dataset: 5,000 movies • Model: Content-based filtering with cosine similarity</p>
</div>
""", unsafe_allow_html=True)