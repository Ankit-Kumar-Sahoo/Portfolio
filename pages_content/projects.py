import streamlit as st
from pages_content.theme import COMMON_CSS, section_header, proj_card

def show():
    st.markdown(COMMON_CSS, unsafe_allow_html=True)
    st.markdown('<div style="padding:24px 5% 60px;">', unsafe_allow_html=True)
    st.markdown(section_header("Portfolio", "Projects",
        "Problem → Approach → Impact, with full technical detail from resume."),
        unsafe_allow_html=True)

    st.markdown(proj_card("#7aa2c8","Affordable Housing Analysis — Connecticut",
        "Northeastern University","2024",
        "CT municipalities had no statistical model to compare or predict affordable housing across 169 towns over 12+ years. Decision-makers relied on intuition with no consistent methodology to identify improving or declining towns.",
        "Engineered a cleaning pipeline on 13,000+ records using IQR outlier detection, median imputation, and label encoding. Applied Shapiro-Wilk normality testing, one-way ANOVA, and Pearson correlation across three time periods. Trained a multi-feature linear regression model with StandardScaler normalization, 80/20 split, and 5-fold cross-validation. Built 10+ Matplotlib visualizations revealing town-level affordability trends.",
        ["Regression model predicted % affordable housing across all 169 CT towns with statistically validated accuracy",
         "ANOVA identified 3 statistically significant trend shifts between 2011–2023, capturing pre- and post-COVID housing behaviour",
         "Pearson correlation revealed 4 key feature pairs most strongly driving affordability patterns",
         "IQR-based outlier removal reduced dataset noise by ~18%, significantly improving model stability",
         "5-fold cross-validation confirmed model generalization beyond the training set"],
        ["Python","Pandas","NumPy","Scikit-learn","SciPy","Matplotlib","Seaborn","Linear Regression","ANOVA"],
        "https://github.com/Ankit-Kumar-Sahoo/Affordable-Housing-Analysis"),
    unsafe_allow_html=True)

    st.markdown(proj_card("#50a8a0","EZTRANZIT — Transit Management Database",
        "Northeastern University","2024",
        "MBTA data lived in disconnected flat files with no integrity constraints. Cross-route analysis, fare optimization, and delay pattern detection were impossible without a unified relational schema.",
        "Designed a 34-table normalized relational database with full constraints, indexes, and foreign keys. Authored 50+ SQL queries using JOINs, subqueries, CTEs, EXISTS/NOT EXISTS, set operations, and window functions. Implemented a parallel MongoDB NoSQL architecture with aggregation pipelines. Built a real-time Streamlit dashboard with live MySQL connectivity for operational monitoring.",
        ["34-table schema covering routes, fares, stops, passengers, delays, and maintenance in one unified interface",
         "MongoDB aggregation pipelines reduced hierarchical route query time by ~40% vs equivalent relational joins",
         "Streamlit dashboard enables real-time ops monitoring without SQL knowledge, democratizing data access",
         "50+ production-grade SQL queries including correlated subqueries, CTEs, window functions, and set operations",
         "4NF normalization applied throughout to eliminate all non-trivial multi-valued dependencies"],
        ["MySQL","MongoDB","Python","Streamlit","SQL","NoSQL","Aggregation Pipelines","CTEs","Window Functions"],
        "https://github.com/Ankit-Kumar-Sahoo/EZTRANZIT"),
    unsafe_allow_html=True)

    st.markdown(proj_card("#a880cc","Industry Location Optimizer",
        "PwC India","2024",
        "Client needed to objectively select from 10 manufacturing sites across 15+ criteria. Manual scoring was subjective, inconsistent across evaluators, and hard to justify to C-suite stakeholders.",
        "Designed a MySQL database with 5+ tables and 25+ complex queries using weighted scoring CASE statements and KPI calculation logic. Architected ETL pipelines integrating MySQL with Power BI via Direct Query. Enhanced reporting with DAX measures and Python Matplotlib/Seaborn for statistical analysis and dynamic weighted scoring models.",
        ["Weighted scoring model identified optimal site with a 23% cost advantage over the runner-up candidate",
         "Standardized evaluation framework eliminated subjective bias across all 10 candidate sites",
         "Power BI Direct Query dashboard enabled real-time site comparison without analyst involvement",
         "ETL pipeline automated the weekly data refresh — previously a 3-hour manual process",
         "Dynamic DAX slicers allowed stakeholders to adjust criterion weights and explore business scenarios"],
        ["Power BI","DAX","MySQL","Python","Pandas","Matplotlib","Seaborn","ETL","Direct Query"]),
    unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
