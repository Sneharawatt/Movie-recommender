# 🚀 Deployment Guide

This guide will help you deploy the Movie Recommender System to various platforms.

## 📋 Prerequisites

- Python 3.8 or higher
- TMDB API key
- Git repository access

## 🌐 Streamlit Cloud (Recommended)

Streamlit Cloud is the easiest way to deploy your Streamlit app for free.

### 1. Prepare Your Repository

Ensure your repository has:
- `requirements.txt` with all dependencies
- `app.py` as the main application file
- All model files in the `model/` directory
- All data files in the `data/` directory

### 2. Deploy to Streamlit Cloud

1. **Fork/Clone the Repository**
   ```bash
   git clone https://github.com/yourusername/movie-recommender-system.git
   cd movie-recommender-system
   ```

2. **Push to GitHub**
   ```bash
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

3. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository
   - Set the path to your app: `app.py`
   - Click "Deploy"

### 3. Configure Environment Variables

In Streamlit Cloud:
1. Go to your app settings
2. Add environment variable: `TMDB_API_KEY`
3. Set value to your TMDB API key
4. Redeploy the app

## 🐳 Docker Deployment

### 1. Create Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### 2. Build and Run

```bash
# Build the image
docker build -t movie-recommender .

# Run the container
docker run -p 8501:8501 -e TMDB_API_KEY=your_key_here movie-recommender
```

## ☁️ Heroku Deployment

### 1. Create Procfile

```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

### 2. Create runtime.txt

```
python-3.9.16
```

### 3. Deploy

```bash
# Install Heroku CLI
heroku create your-app-name
heroku config:set TMDB_API_KEY=your_key_here
git push heroku main
```

## 🔧 Environment Variables

Set these environment variables in your deployment platform:

- `TMDB_API_KEY`: Your TMDB API key
- `APP_TITLE`: Custom app title (optional)
- `APP_ICON`: Custom app icon (optional)

## 📊 Performance Considerations

### Large Model Files

The `similarity.pkl` file is large (176MB). Consider:

1. **Git LFS**: Use Git Large File Storage
   ```bash
   git lfs install
   git lfs track "*.pkl"
   git add .gitattributes
   ```

2. **External Storage**: Store models on cloud storage
   - AWS S3
   - Google Cloud Storage
   - Azure Blob Storage

### Memory Optimization

- Use smaller similarity matrices
- Implement lazy loading
- Cache frequently accessed data

## 🚨 Security Notes

1. **Never commit API keys** to version control
2. **Use environment variables** for sensitive data
3. **Validate user inputs** to prevent injection attacks
4. **Rate limit API calls** to TMDB

## 📈 Monitoring

### Health Checks

Implement health checks for your deployment:

```python
@app.route('/health')
def health_check():
    return {'status': 'healthy', 'timestamp': datetime.now()}
```

### Logging

Add comprehensive logging:

```python
import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
```

## 🆘 Troubleshooting

### Common Issues

1. **Model files not found**
   - Check file paths in `app.py`
   - Ensure files are in correct directories

2. **API key errors**
   - Verify environment variable is set
   - Check API key permissions

3. **Memory issues**
   - Reduce model size
   - Use smaller similarity matrices

### Getting Help

- Check the [README.md](README.md)
- Review [Streamlit documentation](https://docs.streamlit.io)
- Open an issue on GitHub

---

🎉 **Happy Deploying!** Your movie recommender will be live in no time!
