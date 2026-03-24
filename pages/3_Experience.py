import streamlit as st
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from theme import VSCODE_CSS, nav

st.set_page_config(page_title="Experience | AKS", page_icon="💼", layout="wide", initial_sidebar_state="collapsed")
st.markdown(VSCODE_CSS, unsafe_allow_html=True)
st.markdown(nav("exp"), unsafe_allow_html=True)

st.markdown('<div style="padding:44px 6% 60px;">', unsafe_allow_html=True)
st.markdown("""
<div style="font-size:10px;letter-spacing:3px;text-transform:uppercase;
            color:var(--vs-active);margin-bottom:10px;font-family:'JetBrains Mono',monospace;">
  Career
</div>
<div style="font-size:28px;font-weight:700;color:#f0f0f0;margin-bottom:6px;">Experience</div>
<div style="font-size:13px;color:var(--vs-muted);margin-bottom:36px;">
  2.5+ years bridging technical data work with business strategy at enterprise scale.
</div>
""", unsafe_allow_html=True)

experiences = [
    {
        "company": "PwC India · Full-time",
        "role": "Associate — Data Analyst",
        "date": "Apr 2024 – Jun 2025 · 1 yr 3 mos · Pune, India",
        "color": "#007acc",
        "bullets": [
            "Coordinated conversion of enterprise dashboard from <strong>Spotfire → Power BI</strong> using SharePoint & Snowflake; created Python graphics with Matplotlib & Seaborn for <strong>$150M+ asset supervision</strong>",
            "Built multi-page Power BI report and Snowflake database from scratch, achieving <strong>30% reduction in customer risk exposure</strong> through improved risk monitoring",
            "Collaborated with automation engineers using <strong>Power Automate, UiPath & Gen-AI</strong> to streamline HCM workflows with <strong>96% accuracy</strong> in ServiceNow ticket resolution",
            "Developed <strong>Power BI & MySQL POC</strong> for inventory management tracking 500+ SKUs across distributed client locations",
            "Architected ETL pipelines processing <strong>800K+ critical records across 50+ tables</strong> for asset and product risk analysis",
        ],
        "skills": ["Power BI","Snowflake","Python","UiPath","GenAI","Power Automate","MySQL","Azure","SharePoint"],
    },
    {
        "company": "PwC India · Full-time",
        "role": "Specialist — Data Analyst",
        "date": "Jul 2023 – Mar 2024 · 9 mos · Pune, India",
        "color": "var(--vs-type)",
        "bullets": [
            "Migrated enterprise reporting from <strong>Spotfire → Power BI</strong>; designed relational DB architecture with sophisticated SQL on Snowflake for strategic decision-making",
            "Developed standardized data models and enhanced query efficiency for client <strong>risk management systems</strong> enabling real-time monitoring of assets, products & governance",
            "Delivered analytics solutions advancing client capabilities in <strong>risk assessment & asset management</strong>",
        ],
        "skills": ["Power BI","Snowflake","SQL","DAX","Tableau","Data Modeling"],
    },
    {
        "company": "PwC India · Internship",
        "role": "Intern — Data Analyst",
        "date": "Jan 2023 – Jul 2023 · 7 mos · Kolkata, India",
        "color": "var(--vs-func)",
        "bullets": [
            "Migrated enterprise dashboards from <strong>Spotfire → Power BI</strong>; enhanced data models and visualization for key client decision-making",
            "Delivered Power BI reports with data normalized to <strong>3NF</strong> using Snowflake, Oracle & Microsoft SQL Server",
            "Identified critical operational problems through data analysis, delivering insights via reports & threat assessments",
        ],
        "skills": ["Power BI","Oracle","SQL Server","Snowflake","3NF","RPA"],
    },
    {
        "company": "Wipro · Apprenticeship",
        "role": "Digital Skill Readiness Program",
        "date": "Jun 2022 – Sep 2022 · 4 mos",
        "color": "var(--vs-string)",
        "bullets": [
            "Optimized algorithms by reducing <strong>time and space complexity</strong>, applying industry-standard CS practices",
            "Executed analytics projects involving <strong>data cleaning, modeling & dashboard creation</strong>",
        ],
        "skills": ["Python","SQL","OOP","Algorithms","Firebase"],
    },
    {
        "company": "Persistent Systems · Apprenticeship",
        "role": "Martian Internship Program",
        "date": "Apr 2022 – May 2022 · 2 mos · Remote",
        "color": "var(--vs-keyword)",
        "bullets": [
            "Gained hands-on expertise in <strong>data structures, algorithms & software design patterns</strong>",
            "Built foundations in <strong>software development, DB administration & system architecture</strong>",
        ],
        "skills": ["Core Java","OS","Data Structures","SQL","System Architecture"],
    },
]

for exp in experiences:
    badges = "".join([f'<span class="vs-badge">{s}</span>' for s in exp["skills"]])
    bullets_html = "".join([f'<div class="vs-bullet">{b}</div>' for b in exp["bullets"]])
    st.markdown(f"""
    <div class="vs-exp-card" style="border-left-color:{exp["color"]};">
      <div class="vs-exp-company" style="color:{exp["color"]};">{exp["company"]}</div>
      <div class="vs-exp-role">{exp["role"]}</div>
      <div class="vs-exp-date">{exp["date"]}</div>
      {bullets_html}
      <div style="margin-top:14px;">{badges}</div>
    </div>""", unsafe_allow_html=True)

st.markdown('<hr class="vs-divider">', unsafe_allow_html=True)

# ── EDUCATION ─────────────────────────────────────────────────────────────────
st.markdown("""
<div style="font-size:10px;letter-spacing:3px;text-transform:uppercase;
            color:var(--vs-active);margin-bottom:10px;font-family:'JetBrains Mono',monospace;">
  Education
</div>
<div style="font-size:22px;font-weight:700;color:#f0f0f0;margin-bottom:24px;">Education</div>
""", unsafe_allow_html=True)

edu_col1, edu_col2 = st.columns(2, gap="medium")
edu_col1.markdown("""
<div class="vs-edu-card">
  <div style="font-size:10px;letter-spacing:1.5px;text-transform:uppercase;
              color:var(--vs-type);margin-bottom:6px;font-family:'JetBrains Mono',monospace;">
    Northeastern University · Boston, MA
  </div>
  <div style="font-size:17px;font-weight:700;color:#f0f0f0;margin-bottom:4px;">
    MS Data Analytics Engineering
  </div>
  <div style="font-size:12px;color:var(--vs-muted);margin-bottom:8px;">Sep 2025 – May 2027</div>
  <div style="font-size:12px;color:var(--vs-muted);margin-bottom:12px;line-height:1.6;">
    Data Management for Analytics · ML Operations · Machine Learning · Computation &amp; Visualization
  </div>
  <span class="vs-gpa">GPA: 3.9</span>
</div>""", unsafe_allow_html=True)

edu_col2.markdown("""
<div class="vs-edu-card" style="border-top-color:var(--vs-type);">
  <div style="font-size:10px;letter-spacing:1.5px;text-transform:uppercase;
              color:var(--vs-type);margin-bottom:6px;font-family:'JetBrains Mono',monospace;">
    LNCTS · Bhopal, India
  </div>
  <div style="font-size:17px;font-weight:700;color:#f0f0f0;margin-bottom:4px;">
    B.Tech Computer Science &amp; Engineering
  </div>
  <div style="font-size:12px;color:var(--vs-muted);margin-bottom:8px;">Jul 2019 – May 2023</div>
  <div style="font-size:12px;color:var(--vs-muted);margin-bottom:12px;line-height:1.6;">
    DBMS · Data Structures &amp; Algorithms · OOP · Machine Learning · Computer Networks
  </div>
  <span class="vs-gpa" style="color:var(--vs-type);border-color:rgba(78,201,176,0.25);">GPA: 3.6</span>
</div>""", unsafe_allow_html=True)

# ── LEADERSHIP ────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<div class="vs-exp-card" style="border-left-color:var(--vs-func);">
  <div class="vs-exp-company" style="color:var(--vs-func);">Northeastern University · DAESO</div>
  <div class="vs-exp-role">Events &amp; Tech Coordinator</div>
  <div class="vs-exp-date">Nov 2025 – Dec 2027 · Data Analytics Engineering Students Organization</div>
  <div class="vs-bullet">Coordinated faculty talks, workshops, and AI events for <strong>100+ students</strong>, managing end-to-end logistics and speaker outreach</div>
  <div class="vs-bullet">Resolved scheduling conflicts and reallocated tasks across faculty, alumni, and team members ensuring smooth event execution</div>
</div>""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
