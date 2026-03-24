import streamlit as st
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from theme import VSCODE_CSS, nav

st.set_page_config(page_title="Projects | AKS", page_icon="🔬", layout="wide", initial_sidebar_state="collapsed")
st.markdown(VSCODE_CSS, unsafe_allow_html=True)
st.markdown(nav("proj"), unsafe_allow_html=True)

st.markdown('<div style="padding:44px 6% 60px;">', unsafe_allow_html=True)
st.markdown("""
<div style="font-size:10px;letter-spacing:3px;text-transform:uppercase;
            color:var(--vs-active);margin-bottom:10px;font-family:'JetBrains Mono',monospace;">
  Interactive Showcase
</div>
<div style="font-size:28px;font-weight:700;color:#f0f0f0;margin-bottom:6px;">Project Portfolio</div>
<div style="font-size:13px;color:var(--vs-muted);margin-bottom:36px;">
  Every project follows the same framework: what was broken, what was built, what changed.
</div>
""", unsafe_allow_html=True)

projects = [
    {
        "icon": "🏠",
        "title": "Affordable Housing Analysis",
        "org": "Northeastern University — Academic",
        "date": "2024",
        "problem": "Connecticut municipalities had no statistical model to compare or predict affordable housing availability. Decision-makers relied on intuition across 169 towns spanning 12+ years of housing data with no validated methodology.",
        "approach": "Engineered a full cleaning pipeline on 13,000+ records using IQR outlier detection, median imputation, and label encoding. Applied Shapiro-Wilk normality testing, one-way ANOVA, and Pearson correlation across three time periods to statistically validate distribution patterns. Trained a multi-feature linear regression model with StandardScaler normalization, 80/20 train-test split, and 5-fold cross-validation.",
        "stack": ["Python","Pandas","NumPy","Scikit-learn","SciPy","Matplotlib","Seaborn"],
        "impact": [
            "Regression model successfully predicted % affordable housing across all 169 CT towns",
            "ANOVA identified 3 statistically significant trend shifts between 2011–2023",
            "Pearson correlation revealed 4 key feature pairs driving affordability patterns",
            "IQR-based outlier removal reduced dataset noise by ~18%",
        ],
        "link": "https://github.com/Ankit-Kumar-Sahoo/Affordable-Housing-Analysis",
    },
    {
        "icon": "🚇",
        "title": "EZTRANZIT — Transit Database",
        "org": "Northeastern University — Academic",
        "date": "2024",
        "problem": "MBTA transit operations had no unified relational schema, making cross-route analysis, fare optimization, and delay pattern detection impossible. Data lived in disconnected flat files with no integrity constraints.",
        "approach": "Designed a 34-table normalized relational database with full constraints, indexes, and foreign key relationships. Authored 50+ SQL queries using JOINs, subqueries, CTEs, EXISTS/NOT EXISTS, set operations, and window functions. Implemented a parallel MongoDB NoSQL architecture with embedded arrays, references, and aggregation pipelines. Built an interactive Streamlit dashboard with real-time MySQL connectivity.",
        "stack": ["MySQL","MongoDB","Python","Streamlit","SQL","NoSQL","Aggregation Pipelines"],
        "impact": [
            "34-table schema covers routes, fares, stops, passengers, delays, and maintenance",
            "MongoDB aggregation pipelines optimized hierarchical route queries by ~40%",
            "Streamlit dashboard enables real-time ops monitoring without SQL knowledge",
            "Strategic indexing significantly reduced complex query execution time",
        ],
        "link": "https://github.com/Ankit-Kumar-Sahoo/EZTRANZIT",
    },
    {
        "icon": "🤖",
        "title": "HCM Workflow Automation",
        "org": "PwC India — Professional",
        "date": "2024–2025",
        "problem": "The HR team at a major enterprise client manually processed thousands of ServiceNow HCM tickets weekly. Average resolution time was 4+ hours per ticket. Tier-1 requests consumed analyst capacity that should have been spent on higher-value work.",
        "approach": "Collaborated with automation engineers to design end-to-end workflows using UiPath for RPA, Power Automate for orchestration, and Generative AI (OpenAI API + Azure) for natural language ticket classification and response drafting. Built a SQL Server backend to log ticket metadata, resolution paths, and accuracy metrics. Integrated SharePoint for document management throughout the workflow.",
        "stack": ["Python","GenAI","OpenAI API","UiPath RPA","Power Automate","Azure","SQL Server","SharePoint"],
        "impact": [
            "96% ticket resolution accuracy across all Tier-1 ServiceNow requests",
            "Average resolution time dropped from 4 hours to under 8 minutes",
            "Equivalent to ~33 FTE hours saved per week in manual processing",
            "Zero-touch resolution for password resets, onboarding, and standard payroll queries",
        ],
        "link": "#",
    },
    {
        "icon": "🏭",
        "title": "Industry Location Optimizer",
        "org": "PwC India — Professional",
        "date": "2024",
        "problem": "A client needed to select the optimal manufacturing site from 10 candidates across 15+ evaluation criteria including labor cost, infrastructure, tax incentives, and logistics access. The manual scoring process was inconsistent and lacked data-driven validation.",
        "approach": "Designed a MySQL database with 5+ tables and 25+ complex queries using aggregations, CASE statements, and weighted scoring logic. Built a Power BI report with Direct Query connectivity to MySQL for real-time KPI monitoring. Enhanced executive reporting with DAX measures and Python Matplotlib/Seaborn statistical analysis.",
        "stack": ["Power BI","DAX","MySQL","Python","Pandas","Matplotlib","Seaborn","Power Query","ETL"],
        "impact": [
            "Weighted scoring model identified optimal site with 23% cost advantage over runner-up",
            "Standardized evaluation eliminated subjective bias across all 10 candidate sites",
            "C-suite Power BI dashboard enabled real-time site comparison without analyst involvement",
            "ETL pipeline automated data refresh — previously a 3-hour manual weekly process",
        ],
        "link": "#",
    },
    {
        "icon": "📊",
        "title": "Enterprise Dashboard Migration",
        "org": "PwC India — Professional",
        "date": "2023–2025",
        "problem": "A major financial client's enterprise reporting ran on Spotfire with fragmented data sources. Reports required manual refresh cycles, lacked drill-through capability, and couldn't support the asset management team's $150M+ portfolio oversight needs.",
        "approach": "Led end-to-end migration from Spotfire to Power BI. Designed Snowflake architecture as a consolidated data warehouse. Built multi-page Power BI reports with row-level security, DAX measures, and automated refresh. Integrated SharePoint for document management. Created a Python analytics layer with Matplotlib and Seaborn for statistical overlays on portfolio performance.",
        "stack": ["Power BI","Snowflake","MySQL","DAX","Python","Matplotlib","Seaborn","SharePoint","Azure"],
        "impact": [
            "Enabled real-time supervision of $150M+ in assets — previously a 2-day reporting lag",
            "30% reduction in customer risk exposure through improved risk monitoring dashboards",
            "800K+ critical records processed across 50+ tables in automated ETL pipelines",
            "Eliminated 3-day manual report generation cycle with fully automated refresh",
        ],
        "link": "#",
    },
]

for p in projects:
    badges = "".join([f'<span class="vs-badge">{t}</span>' for t in p["stack"]])
    impact_items = "".join([
        f'<div style="font-size:13px;line-height:1.75;color:var(--vs-text);padding:3px 0 3px 16px;position:relative;">'
        f'<span style="position:absolute;left:0;color:var(--vs-active);">✓</span> {item}</div>'
        for item in p["impact"]
    ])

    with st.expander(f'{p["icon"]}  {p["title"]}  ·  {p["org"]}  ({p["date"]})', expanded=False):
        col_left, col_right = st.columns([1, 1], gap="large")

        with col_left:
            st.markdown(f"""
            <div style="font-size:10px;letter-spacing:1.5px;text-transform:uppercase;
                        color:var(--vs-keyword);margin-bottom:6px;font-family:'JetBrains Mono',monospace;">
              The Problem
            </div>
            <div style="font-size:13px;line-height:1.8;color:var(--vs-muted);margin-bottom:22px;">
              {p["problem"]}
            </div>
            <div style="font-size:10px;letter-spacing:1.5px;text-transform:uppercase;
                        color:var(--vs-string);margin-bottom:6px;font-family:'JetBrains Mono',monospace;">
              Approach
            </div>
            <div style="font-size:13px;line-height:1.8;color:var(--vs-muted);">
              {p["approach"]}
            </div>
            """, unsafe_allow_html=True)

        with col_right:
            st.markdown(f"""
            <div style="font-size:10px;letter-spacing:1.5px;text-transform:uppercase;
                        color:var(--vs-type);margin-bottom:8px;font-family:'JetBrains Mono',monospace;">
              Tech Stack
            </div>
            <div style="margin-bottom:22px;">{badges}</div>
            <div class="vs-impact-box">
              <div style="font-size:10px;letter-spacing:1.5px;text-transform:uppercase;
                          color:var(--vs-comment);margin-bottom:10px;font-family:'JetBrains Mono',monospace;">
                Business Impact
              </div>
              {impact_items}
            </div>
            """, unsafe_allow_html=True)
            if p["link"] != "#":
                st.markdown(f'<br><a href="{p["link"]}" target="_blank" class="vs-gh-link">View on GitHub →</a>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
