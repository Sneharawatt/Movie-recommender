# Movie Recommender System 🎬

A content-based movie recommendation system built with Python, Streamlit, and machine learning techniques. This system analyzes movie features like genres, keywords, cast, and crew to provide personalized movie recommendations.

## ✨ Features

- **Content-Based Filtering**: Recommends movies based on similar content features
- **Interactive Web Interface**: Built with Streamlit for easy user interaction
- **Movie Posters & Details**: Displays movie posters and links to TMDB for more information
- **Smart Recommendations**: Uses cosine similarity to find the most similar movies
- **Real-time API Integration**: Fetches movie data from The Movie Database (TMDB) API

## 🚀 Live Demo

The application is deployed and ready to use with a modern, responsive interface.

## 🛠️ Technologies Used

- **Python 3.8+**
- **Streamlit** - Web application framework
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **Scikit-learn** - Machine learning algorithms
- **Pickle** - Model serialization
- **TMDB API** - Movie database integration

## 📁 Project Structure

```
movie-recommender-system/
├── app.py                 # Main Streamlit application
├── model/                 # Trained models and data
│   ├── movies.pkl        # Movie dataset
│   ├── movies_list.pkl   # Processed movie list
│   └── similarity.pkl    # Similarity matrix
├── data/                  # Raw datasets
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
├── notebooks/             # Jupyter notebooks
│   └── movie-recommender-system.ipynb
├── requirements.txt       # Python dependencies
└── README.md             # Project documentation
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/movie-recommender-system.git
   cd movie-recommender-system
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Get TMDB API Key**
   - Visit [The Movie Database](https://www.themoviedb.org/settings/api)
   - Create an account and request an API key
   - Update the `API_KEY` variable in `app.py`

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser**
   - Navigate to `http://localhost:8501`
   - Start getting movie recommendations!

## 📊 How It Works

### 1. Data Processing
- Merges movie and credits datasets
- Extracts key features: genres, keywords, cast, crew, overview
- Cleans and preprocesses text data

### 2. Feature Engineering
- Converts text features to numerical vectors using TF-IDF
- Creates feature vectors for each movie

### 3. Similarity Calculation
- Computes cosine similarity between all movie pairs
- Generates similarity matrix for quick recommendations

### 4. Recommendation Engine
- Finds movies with highest similarity scores
- Returns top 5 most similar movies

## 🎯 Usage

1. **Select a Movie**: Choose from the dropdown list of available movies
2. **Get Recommendations**: Click the "Recommend" button
3. **Explore Results**: View recommended movies with posters and details
4. **Learn More**: Click on movie links to visit TMDB for additional information

## 📈 Model Performance

- **Dataset Size**: 5,000 movies from TMDB
- **Features Used**: Genres, keywords, cast, crew, overview
- **Similarity Metric**: Cosine similarity
- **Recommendation Quality**: Content-based filtering ensures relevant suggestions

## 🔧 Customization

### Adding New Movies
- Update the CSV datasets with new movie information
- Retrain the similarity matrix using the Jupyter notebook
- Update the pickle files

### Modifying Features
- Edit the feature extraction in the notebook
- Adjust similarity thresholds
- Modify the number of recommendations

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Setup
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [The Movie Database (TMDB)](https://www.themoviedb.org/) for providing the movie dataset and API
- [Streamlit](https://streamlit.io/) for the web application framework
- [Scikit-learn](https://scikit-learn.org/) for machine learning algorithms

## 📞 Contact

- **Project Link**: [https://github.com/yourusername/movie-recommender-system](https://github.com/yourusername/movie-recommender-system)
- **Issues**: [GitHub Issues](https://github.com/yourusername/movie-recommender-system/issues)

---

⭐ **Star this repository if you found it helpful!**
