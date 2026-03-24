# Ankit Kumar Sahoo — Streamlit Portfolio

A full interactive data portfolio built with Python + Streamlit.

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. (Optional) Add your resume PDF
cp your_resume.pdf assets/resume.pdf

# 3. Run
streamlit run app.py
```

Opens at **http://localhost:8501**

## 📁 Structure

```
portfolio_streamlit/
├── app.py                  # Home / Hero page
├── pages/
│   ├── 1_Projects.py       # Interactive project demos
│   ├── 2_Skills.py         # Skills radar + badge matrix
│   ├── 3_Experience.py     # Full experience timeline
│   └── 4_Contact.py        # Contact form + resume download
├── assets/
│   ├── photo.jpeg          # Your headshot
│   └── resume.pdf          # Drop your PDF here
├── .streamlit/
│   └── config.toml         # Theme config
└── requirements.txt
```

## 🌐 Deploy to Streamlit Cloud (Free)

1. Push this folder to a GitHub repo
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repo → select `app.py` → Deploy

Your portfolio will be live at `https://yourname-portfolio.streamlit.app`

## ✏️ Customization

- **Add a project**: Copy a project block in `pages/1_Projects.py` and add your own Plotly chart
- **Update skills**: Edit the `skill_groups` list in `pages/2_Skills.py`
- **Resume**: Drop `resume.pdf` into `assets/` — the download button activates automatically
