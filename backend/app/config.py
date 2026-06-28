import os
import json
from dotenv import load_dotenv

load_dotenv(override=False)  # Render's env vars take priority

# API Keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
OCR_API_KEYS = os.getenv("OCR_API_KEYS", "").split(",")  # comma-separated list

# Security
SECRET_KEY = os.getenv("SECRET_KEY", "supersecretchangeit")

# Admin & Bot
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "shrishanthsandigawad399@gmail.com")
BOT_API_KEY = os.getenv("BOT_API_KEY")

# URLs
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")

# Database
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./storage.db")

# Storage (fallback, but we use Cloudinary)
STORAGE_PATH = os.getenv("STORAGE_PATH", "./storage")

# Google OAuth
GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")

# Cloudinary
CLOUDINARY_CLOUD_NAME = os.getenv("CLOUDINARY_CLOUD_NAME")
CLOUDINARY_API_KEY = os.getenv("CLOUDINARY_API_KEY")
CLOUDINARY_API_SECRET = os.getenv("CLOUDINARY_API_SECRET")