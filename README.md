# Amazon Sales Lens 3D — Streamlit deployment

## Files
- `app.py`: Streamlit launcher
- `index.html`: your original Amazon Sales Lens website
- `requirements.txt`: Python dependency for Streamlit Community Cloud

## Run locally
```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Deploy
Push all three files to the root of a GitHub repository. In Streamlit Community
Cloud, create an app from that repository, select `app.py` as the main file,
and deploy.
