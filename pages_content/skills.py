import streamlit as st
import plotly.graph_objects as go
from pages_content.theme import COMMON_CSS, section_header, sk_group

def show():
    st.markdown(COMMON_CSS, unsafe_allow_html=True)
    st.markdown('<div style="padding:24px 5% 60px;">', unsafe_allow_html=True)
    st.markdown(section_header("Tech Stack", "Skills & Tools",
        "Every tool listed has been used in production or academic projects."),
        unsafe_allow_html=True)

    col_radar, col_certs = st.columns([1, 1], gap="large")

    with col_radar:
        st.markdown('<div style="font-size:13px;font-weight:600;color:#e8e2da;margin-bottom:14px;">Skill Proficiency Radar</div>', unsafe_allow_html=True)
        cats = ['Data Analysis','ML & MLOps','Automation & Cloud','Visualization & BI','Databases','Programming']
        vals = [92, 80, 88, 95, 90, 85]
        fig = go.Figure(go.Scatterpolar(
            r=vals + [vals[0]], theta=cats + [cats[0]],
            fill='toself',
            fillcolor='rgba(212,112,30,0.1)',
            line=dict(color='#d4701e', width=2),
            marker=dict(color='#d4701e', size=6)
        ))
        fig.update_layout(
            polar=dict(
                bgcolor='#211e1b',
                radialaxis=dict(visible=True, range=[0,100], gridcolor='#38322b',
                                tickfont=dict(color='#554e46', size=9), ticksuffix='%'),
                angularaxis=dict(gridcolor='#38322b', tickfont=dict(color='#8a7e72', size=11))
            ),
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#8a7e72', family='DM Sans'),
            height=340, margin=dict(l=50,r=50,t=30,b=30), showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

    with col_certs:
        st.markdown('<div style="font-size:13px;font-weight:600;color:#e8e2da;margin-bottom:14px;">Certifications</div>', unsafe_allow_html=True)
        certs = [
            ("✓","Java","Oracle · Completed","#6aaa7a"),
            ("✓","Power BI","Microsoft · Completed","#6aaa7a"),
            ("✓","UiPath RPA","UiPath · Completed","#6aaa7a"),
            ("✓","Oracle SQL","Oracle · Completed","#6aaa7a"),
            ("✓","SQL Bootcamp","Udemy · Completed","#6aaa7a"),
            ("✓","DSA","Completed","#6aaa7a"),
            ("…","ML A-Z","Udemy · In Progress","#c89840"),
            ("…","AWS","In Progress","#c89840"),
        ]
        c1, c2 = st.columns(2)
        for i, (icon, name, issuer, col) in enumerate(certs):
            with (c1 if i % 2 == 0 else c2):
                st.markdown(f"""<div class="cert-card">
                  <span style="color:{col};font-weight:700;font-size:14px;">{icon}</span>
                  <div><div style="font-size:12px;color:#e8e2da;font-weight:500;">{name}</div>
                  <div style="font-size:11px;color:{col};">{issuer}</div></div>
                </div>""", unsafe_allow_html=True)

    st.markdown('<div style="height:32px;"></div>', unsafe_allow_html=True)

    skill_groups = [
        ("Data Analysis & Math","#7aa2c8",["Python","Pandas","NumPy","ANOVA","Pearson Correlation","Shapiro-Wilk","IQR Detection","Linear Regression","EDA","3NF"]),
        ("ML & MLOps","#a880cc",["Scikit-learn","TensorFlow","Cross-Validation","SMOTE","Gradient Descent","Docker","Apache Airflow","GitHub Actions CI/CD"]),
        ("Automation & Cloud","#c89840",["UiPath RPA","Power Automate","OpenAI / GenAI","Azure","GCP","SharePoint","ServiceNow","ETL Pipelines"]),
        ("Visualization & BI","#d4701e",["Power BI","DAX","Tableau","Spotfire","Matplotlib","Seaborn","Plotly","Streamlit","Power Query"]),
        ("Databases","#6aaa7a",["Snowflake","MySQL","PostgreSQL","MongoDB","Oracle DB","SQL Server","CTEs","Window Functions","Indexing"]),
        ("Programming","#50a8a0",["Python","SQL","Java","C++","Git","GitHub","OOP","DSA","NLTK","TextBlob"]),
    ]
    cols = st.columns(3, gap="small")
    for i, (title, color, skills) in enumerate(skill_groups):
        with cols[i % 3]:
            st.markdown(sk_group(title, color, skills), unsafe_allow_html=True)
            st.markdown('<div style="height:10px;"></div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
