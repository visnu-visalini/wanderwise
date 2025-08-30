# 📁 Files to Upload to GitHub Repository

## Essential Files (Upload these first):

### 1. Main Application File
- `app_minimal.py` - Main Streamlit application

### 2. Configuration Files
- `requirements_deploy.txt` - Rename to `requirements.txt` when uploading
- `config.py` - Application configuration
- `.env` - Environment variables (optional, can set in Streamlit Cloud)

### 3. Streamlit Configuration
- `.streamlit/config.toml` - Streamlit settings

### 4. Component Files (Upload entire folders)
- `components/` folder - All UI components
- `data/` folder - Historical images data
- `utils/` folder - Utility functions
- `static/` folder - Your Taj Mahal and Praghatheswar Temple images

## 🚀 Quick Upload Steps:

1. Go to: https://github.com/rohithfregin662/wanderwise
2. Click "uploading an existing file"
3. Drag and drop files from `wanderwise_deploy` folder
4. **Important:** Rename `requirements_deploy.txt` to `requirements.txt`
5. Commit changes

## 📋 File Structure After Upload:
```
wanderwise/
├── app_minimal.py
├── requirements.txt
├── config.py
├── .env
├── .streamlit/
│   └── config.toml
├── components/
│   ├── historical_component.py
│   ├── map_component.py
│   └── ... (other components)
├── data/
│   └── historical_images.py
├── utils/
│   ├── tourist_guide.py
│   └── ... (other utilities)
└── static/
    └── images/
        ├── taj_mahal_historical.jpg
        └── praghatheswar_temple_old.jpg
        └── praghatheswar_temple_now.jpg
```

## ⚠️ Important Notes:
- Make sure to rename `requirements_deploy.txt` to `requirements.txt`
- Keep the folder structure intact
- Your temple images are in `static/images/` folder
- Don't upload `__pycache__` folders or `.pyc` files
