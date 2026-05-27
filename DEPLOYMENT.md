# Deployment & Sharing Guide

## 1. Run Locally
```bash
pip install -r requirements.txt
python main.py
streamlit run app.py
# open http://localhost:8501
```

## 2. Push to GitHub
```bash
git init
git add .
git commit -m "Interactive Dashboard Project"
git branch -M main
git remote add origin https://github.com/<user>/interactive-dashboard.git
git push -u origin main
```

## 3. Deploy on Streamlit Community Cloud (free)
1. Go to https://share.streamlit.io and sign in with GitHub.
2. Click **New app**.
3. Select the repo, branch `main`, and main file `app.py`.
4. Click **Deploy**. You will get a public URL like `https://<app>.streamlit.app`.

## 4. Alternative: Hugging Face Spaces
- Create a new Space → SDK **Streamlit** → upload repo. Done.

## 5. Share Professionally
- Pin the repo on your GitHub profile.
- Add the live URL + screenshot to your README.
- Add the live URL to your LinkedIn featured section and resume.
