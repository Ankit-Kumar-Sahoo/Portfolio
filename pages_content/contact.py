import streamlit as st
from pathlib import Path
from pages_content.theme import COMMON_CSS, section_header

def show():
    st.markdown(COMMON_CSS, unsafe_allow_html=True)
    st.markdown('<div style="padding:24px 5% 60px;">', unsafe_allow_html=True)
    st.markdown(section_header("Get in Touch", "Contact Me",
        "Targeting Data Analyst and ML Engineering co-ops and full-time roles. May 2026 start. Open to remote and hybrid."),
        unsafe_allow_html=True)

    col_info, col_form = st.columns([1, 1.3], gap="large")

    with col_info:
        photo_path = Path(__file__).parent.parent / "assets" / "photo.jpg"
        if photo_path.exists():
            st.image(str(photo_path), use_container_width=True)
        st.markdown('<div style="height:14px;"></div>', unsafe_allow_html=True)
        st.markdown("""<div class="avail" style="margin-bottom:14px;"><div class="avail-dot"></div>Open to Co-op / Internship — May 2026</div>
        <div style="font-size:13px;color:#8a7e72;line-height:1.8;margin-bottom:18px;">
          Boston, MA. Open to remote &amp; hybrid. Requires H-1B sponsorship consideration.
        </div>""", unsafe_allow_html=True)

        links = [
            ("@","Northeastern Email","sahoo.anki@northeastern.edu","mailto:sahoo.anki@northeastern.edu"),
            ("@","Personal Email","ankitsahoo0703@gmail.com","mailto:ankitsahoo0703@gmail.com"),
            ("in","LinkedIn","linkedin.com/in/mrankitsahoo","https://www.linkedin.com/in/mrankitsahoo"),
            ("gh","GitHub","github.com/Ankit-Kumar-Sahoo","https://github.com/Ankit-Kumar-Sahoo"),
            ("tel","Phone","857-746-8119","tel:+18577468119"),
        ]
        for icon, label, display, href in links:
            st.markdown(f"""<a href="{href}" target="_blank" class="c-link">
              <span style="color:#d4701e;width:24px;text-align:center;font-weight:700;font-size:14px;">{icon}</span>
              <div>
                <div style="font-size:10px;color:#8a7e72;text-transform:uppercase;letter-spacing:1px;margin-bottom:2px;">{label}</div>
                <div>{display}</div>
              </div>
            </a>""", unsafe_allow_html=True)

    with col_form:
        st.markdown("""<div style="background:#211e1b;border:1px solid #38322b;border-radius:10px;
          padding:26px;border-top:2px solid #d4701e;">
          <div style="font-family:Syne,sans-serif;font-size:17px;font-weight:700;color:#e8e2da;margin-bottom:4px;">Send a Message</div>
          <div style="font-size:12px;color:#8a7e72;margin-bottom:16px;">I'll get back to you within 24 hours.</div>
        </div>""", unsafe_allow_html=True)

        st.markdown("""<style>
        .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div>div {
          background:#181614!important;border:1px solid #38322b!important;color:#e8e2da!important;
          border-radius:6px!important;font-family:'DM Sans',sans-serif!important;
        }
        .stTextInput>div>div>input:focus,.stTextArea>div>div>textarea:focus{border-color:#d4701e!important;}
        label{color:#8a7e72!important;font-size:11px!important;text-transform:uppercase!important;letter-spacing:1px!important;font-weight:600!important;}
        </style>""", unsafe_allow_html=True)

        name  = st.text_input("Your Name", placeholder="Jane Smith")
        email = st.text_input("Your Email", placeholder="jane@company.com")
        company = st.text_input("Company (optional)", placeholder="Company name")
        subject = st.selectbox("Subject", ["Internship / Co-op Opportunity","Full-time Role","Project Collaboration","Just saying hi"])
        message = st.text_area("Message", placeholder="Tell me about the opportunity...", height=120)

        if st.button("Send Message", type="primary", use_container_width=True):
            if not name or not email or not message:
                st.error("Please fill in Name, Email, and Message.")
            else:
                st.success(f"Message received from {name}! I'll be in touch at {email} shortly.")

    st.markdown('</div>', unsafe_allow_html=True)
