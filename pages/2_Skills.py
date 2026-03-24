import streamlit as st
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from theme import VSCODE_CSS, nav

st.set_page_config(page_title="Skills | AKS", page_icon="⚙️", layout="wide", initial_sidebar_state="collapsed")
st.markdown(VSCODE_CSS, unsafe_allow_html=True)
st.markdown(nav("skill"), unsafe_allow_html=True)

st.markdown('<div style="padding:44px 6% 60px;">', unsafe_allow_html=True)
st.markdown("""
<div style="font-size:10px;letter-spacing:3px;text-transform:uppercase;
            color:var(--vs-active);margin-bottom:10px;font-family:'JetBrains Mono',monospace;">
  Tech Stack
</div>
<div style="font-size:28px;font-weight:700;color:#f0f0f0;margin-bottom:6px;">Skills &amp; Tools</div>
<div style="font-size:13px;color:var(--vs-muted);margin-bottom:36px;">
  Grouped by domain for quick ATS scanning. Every tool listed has been used in production or academic projects.
</div>
""", unsafe_allow_html=True)

skill_groups = [
    {
        "title": "Data Analysis & Mathematics",
        "color": "var(--vs-keyword)",
        "skills": ["Python","Pandas","NumPy","Statistical Hypothesis Testing","ANOVA","Pearson Correlation",
                   "Shapiro-Wilk","IQR Outlier Detection","Median Imputation","Linear Regression",
                   "Dimensional Modeling","EDA","3NF Normalization"],
    },
    {
        "title": "Machine Learning & MLOps",
        "color": "var(--vs-type)",
        "skills": ["Scikit-learn","TensorFlow","Feature Engineering","Cross-Validation","SMOTE",
                   "Gradient Descent","Logistic Regression","MLOps Pipelines","Docker",
                   "Apache Airflow","GitHub Actions CI/CD"],
    },
    {
        "title": "Automation, Cloud & AI",
        "color": "var(--vs-string)",
        "skills": ["UiPath RPA","Power Automate","OpenAI / GenAI","Azure","GCP",
                   "SharePoint","Workday","ServiceNow","ETL Pipelines","Redshift"],
    },
    {
        "title": "Visualization & BI",
        "color": "var(--vs-func)",
        "skills": ["Power BI","DAX","Tableau","Spotfire","Matplotlib","Seaborn",
                   "Plotly","Streamlit","KPI Dashboards","Power Query"],
    },
    {
        "title": "Databases & Data Engineering",
        "color": "var(--vs-number)",
        "skills": ["Snowflake","MySQL","PostgreSQL","MongoDB","Oracle DB","Microsoft SQL Server",
                   "Google Firebase","NoSQL Aggregation Pipelines","CTEs","Window Functions",
                   "Correlated Subqueries","Indexing & Optimization"],
    },
    {
        "title": "Programming & Dev",
        "color": "var(--vs-comment)",
        "skills": ["Python","SQL","Java","C++","Git","GitHub",
                   "Jupyter Notebooks","OOP","Data Structures & Algorithms","NLTK","TextBlob"],
    },
]

col1, col2 = st.columns(2, gap="medium")
for i, g in enumerate(skill_groups):
    col = col1 if i % 2 == 0 else col2
    badges = "".join([
        f'<span class="vs-badge" style="color:{g["color"]};border-color:{g["color"]}33;">{s}</span>'
        for s in g["skills"]
    ])
    col.markdown(f"""
    <div class="vs-skill-group">
      <div class="vs-skill-group-title" style="color:{g["color"]};">{g["title"]}</div>
      <div>{badges}</div>
    </div>""", unsafe_allow_html=True)

st.markdown('<hr class="vs-divider">', unsafe_allow_html=True)

# ── CERTIFICATIONS ────────────────────────────────────────────────────────────
st.markdown("""
<div style="font-size:10px;letter-spacing:3px;text-transform:uppercase;
            color:var(--vs-active);margin-bottom:10px;font-family:'JetBrains Mono',monospace;">
  Certifications
</div>
<div style="font-size:22px;font-weight:700;color:#f0f0f0;margin-bottom:24px;">Certifications</div>
""", unsafe_allow_html=True)

certs = [
    ("✅", "Java",                    "Oracle Certified",   "done"),
    ("✅", "Power BI",                "Microsoft",          "done"),
    ("✅", "UiPath RPA",              "UiPath Certified",   "done"),
    ("✅", "Oracle SQL",              "Oracle Certified",   "done"),
    ("✅", "SQL Bootcamp",            "Udemy",              "done"),
    ("✅", "Data Structures & Algo",  "Completed",          "done"),
    ("🔄", "Machine Learning A-Z",    "Udemy — In Progress","wip"),
    ("🔄", "Amazon AWS",              "In Progress",        "wip"),
]

cert_cols = st.columns(4)
for i, (icon, name, issuer, status) in enumerate(certs):
    col = cert_cols[i % 4]
    status_color = "#3fb950" if status == "done" else "var(--vs-string)"
    status_text  = "Completed" if status == "done" else "In Progress"
    col.markdown(f"""
    <div class="vs-cert">
      <span style="font-size:18px;">{icon}</span>
      <div>
        <div class="vs-cert-name">{name}</div>
        <div style="font-size:11px;color:{status_color};font-family:'JetBrains Mono',monospace;margin-top:2px;">{status_text}</div>
        <div style="font-size:10px;color:#444;margin-top:1px;">{issuer}</div>
      </div>
    </div>""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
