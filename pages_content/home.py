import streamlit as st
from pathlib import Path
from pages_content.theme import COMMON_CSS

def show():
    st.markdown(COMMON_CSS, unsafe_allow_html=True)

    photo_path = Path(__file__).parent.parent / "assets" / "photo.jpg"

    col_photo, col_text = st.columns([1, 1], gap="small")

    with col_photo:
        if photo_path.exists():
            st.image(str(photo_path), use_container_width=True)

    with col_text:
        st.markdown("""
        <div style="background:#181614;padding:52px 7% 48px;border-left:1px solid #38322b;
          min-height:calc(100vh - 100px);display:flex;flex-direction:column;justify-content:flex-end;">
          <div class="avail"><div class="avail-dot"></div>Open to Co-op / Internship — May 2026</div>
          <div class="eyebrow">Data Analyst &amp; ML Engineer</div>
          <div class="hero-name">Ankit Kumar<br><span>Sahoo</span></div>
          <div class="hero-pitch">
            I am a <strong>Master's student in Data Analytics Engineering</strong> at Northeastern University
            (GPA 3.9), bringing <strong>2.5+ years of professional experience at PwC India</strong> where I
            worked in a dual capacity as both a <em>Business Analyst</em> and a <em>Data Analyst</em>.
            This rare combination means I don't just build dashboards and pipelines — I understand the
            <strong>business decisions they need to drive</strong>. I thrive at the intersection of
            <strong>technical execution and strategic business thinking</strong>.
          </div>
          <div style="margin-bottom:30px;">
            <a href="mailto:sahoo.anki@northeastern.edu" style="display:inline-block;padding:10px 28px;background:#d4701e;color:#ffffff;font-size:13px;font-weight:600;text-decoration:none;border-radius:6px;font-family:DM Sans,sans-serif;">Contact Me</a>
          </div>
          <div class="hero-links">
            <a href="mailto:sahoo.anki@northeastern.edu">Northeastern Email</a>
            <a href="mailto:ankitsahoo0703@gmail.com">Personal Email</a>
            <a href="https://github.com/Ankit-Kumar-Sahoo" target="_blank">GitHub</a>
            <a href="https://www.linkedin.com/in/mrankitsahoo" target="_blank">LinkedIn</a>
            <a href="tel:+18577468119">857-746-8119</a>
          </div>
        </div>
        """, unsafe_allow_html=True)
