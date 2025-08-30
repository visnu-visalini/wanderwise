# 🚀 WanderWise+ Deployment Guide

## 📋 Quick Deployment Options

### Option 1: Streamlit Community Cloud (Recommended - FREE)

1. **Create GitHub Repository:**
   - Go to [GitHub.com](https://github.com) and create a new repository
   - Name it `wanderwise-app`
   - Upload all project files

2. **Deploy on Streamlit Cloud:**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository
   - Set main file: `app_minimal.py`
   - Click "Deploy"

3. **Environment Variables:**
   Add these in Streamlit Cloud settings:
   ```
   FOURSQUARE_API_KEY=your_key_here
   OPENAI_API_KEY=your_key_here
   DEEPSEEK_API_KEY=your_key_here
   ```

### Option 2: Heroku (Free Tier Available)

1. **Install Heroku CLI**
2. **Create Procfile:**
   ```
   web: streamlit run app_minimal.py --server.port=$PORT --server.address=0.0.0.0
   ```
3. **Deploy:**
   ```bash
   heroku create wanderwise-app
   git push heroku main
   ```

### Option 3: Railway (Modern Alternative)

1. Go to [railway.app](https://railway.app)
2. Connect GitHub repository
3. Deploy automatically

### Option 4: Render (Free Tier)

1. Go to [render.com](https://render.com)
2. Connect GitHub repository
3. Set build command: `pip install -r requirements_deploy.txt`
4. Set start command: `streamlit run app_minimal.py`

## 📁 Required Files for Deployment

- `app_minimal.py` (main application)
- `requirements_deploy.txt` (dependencies)
- `.streamlit/config.toml` (configuration)
- All component files and data files
- Static images in `static/images/`

## 🔧 Pre-Deployment Checklist

- [ ] All API keys configured
- [ ] Images uploaded to static folder
- [ ] Dependencies optimized
- [ ] Error handling implemented
- [ ] Configuration files created

## 🌐 Expected Live URL Format

After deployment, your app will be available at:
- Streamlit Cloud: `https://your-app-name.streamlit.app`
- Heroku: `https://wanderwise-app.herokuapp.com`
- Railway: `https://wanderwise-app.railway.app`
- Render: `https://wanderwise-app.onrender.com`

## 📞 Support

If you encounter issues during deployment, check:
1. All files are uploaded correctly
2. API keys are set in environment variables
3. Dependencies are compatible
4. Image paths are correct for cloud deployment
