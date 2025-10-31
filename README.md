# PlumbID Streamlit Frontend

A Streamlit web app for searching plumbing parts data.

## Features

- 🔍 Search plumbing parts by name, brand, MPN, category, or compatible models
- 📊 View detailed part information including specifications and datasheets
- ⚡ Real-time search powered by PlumbID REST API

## Files

- `streamlit_app.py` - Main Streamlit application
- `requirements.txt` - Python dependencies

## Deployment to Streamlit Cloud

### Step 1: Push to GitHub

```bash
git add streamlit_app.py requirements.txt README.md
git commit -m "Add Streamlit frontend"
git push origin main
```

### Step 2: Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click "Create app"
3. Select your GitHub repository
4. Set main file path: `streamlit_app.py`
5. Click "Deploy"

### Step 3: Configure API Connection

In Streamlit Cloud settings, add a secret:
- Key: `API_BASE`
- Value: `https://your-replit-api-url.replit.dev`

## Local Development

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## API Backend

This frontend connects to a Flask REST API backend hosted on Replit.

Endpoints:
- `GET /health` - Health check
- `GET /search?q=<query>` - Search parts
