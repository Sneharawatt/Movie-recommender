#!/usr/bin/env python3
"""
Setup script for Movie Recommender System
"""

import os
import sys
import subprocess
import shutil

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python {sys.version.split()[0]} detected")
    return True

def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing requirements: {e}")
        return False

def create_config():
    """Create local configuration file"""
    config_file = "config_local.py"
    if not os.path.exists(config_file):
        print("⚙️  Creating local configuration file...")
        shutil.copy("config.py", config_file)
        print("✅ Configuration file created!")
        print("📝 Please edit 'config_local.py' and add your TMDB API key")
    else:
        print("✅ Configuration file already exists")

def check_files():
    """Check if required files exist"""
    required_files = [
        "model/movies_list.pkl",
        "model/similarity.pkl",
        "data/tmdb_5000_movies.csv",
        "data/tmdb_5000_credits.csv"
    ]
    
    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    if missing_files:
        print("⚠️  Missing required files:")
        for file_path in missing_files:
            print(f"   - {file_path}")
        print("📥 Please ensure all data files are in place")
        return False
    else:
        print("✅ All required files found")
        return True

def main():
    """Main setup function"""
    print("🎬 Movie Recommender System Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        sys.exit(1)
    
    # Create configuration
    create_config()
    
    # Check files
    check_files()
    
    print("\n🎉 Setup completed!")
    print("\n📋 Next steps:")
    print("1. Edit 'config_local.py' and add your TMDB API key")
    print("2. Run: streamlit run app.py")
    print("3. Open http://localhost:8501 in your browser")
    print("\n📚 For more information, see README.md")

if __name__ == "__main__":
    main()
