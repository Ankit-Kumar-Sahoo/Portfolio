import streamlit as st
import base64, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from theme import VSCODE_CSS, nav

st.set_page_config(page_title="Contact | AKS", page_icon="✉️", layout="wide", initial_sidebar_state="collapsed")
st.markdown(VSCODE_CSS, unsafe_allow_html=True)
st.markdown(nav("cont"), unsafe_allow_html=True)

st.markdown('<div style="padding:44px 6% 60px;">', unsafe_allow_html=True)
st.markdown("""
<div style="font-size:10px;letter-spacing:3px;text-transform:uppercase;
            color:var(--vs-active);margin-bottom:10px;font-family:'JetBrains Mono',monospace;">
  Get in Touch
</div>
<div style="font-size:28px;font-weight:700;color:#f0f0f0;margin-bottom:6px;">Contact Me</div>
<div style="font-size:13px;color:var(--vs-muted);margin-bottom:36px;">
  Targeting Data Analyst and ML Engineering co-ops and full-time roles. May 2026 start.
</div>
""", unsafe_allow_html=True)

left_col, right_col = st.columns([1, 1.3], gap="large")

with left_col:
    photo_path = os.path.join(os.path.dirname(__file__), "..", "assets", "photo.jpeg")
    if os.path.exists(photo_path):
        with open(photo_path, "rb") as f:
            photo_b64 = base64.b64encode(f.read()).decode()
        st.markdown(f"""
        <img src="data:image/jpeg;base64,{photo_b64}"
             style="width:100%;border-radius:4px;object-fit:cover;max-height:340px;
                    object-position:center top;border:1px solid var(--vs-border);margin-bottom:24px;">
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="vs-avail" style="margin-bottom:20px;">
      <div class="vs-avail-dot"></div>Open to Co-op / Internship — May 2026
    </div>
    <div style="font-size:13px;color:var(--vs-muted);line-height:1.9;margin-bottom:24px;">
      Targeting <strong style="color:var(--vs-text);">Data Analyst</strong> and
      <strong style="color:var(--vs-text);">ML Engineering</strong> co-ops and full-time roles.
      Based in Boston, MA. Open to remote and hybrid positions.
      Requires H-1B sponsorship consideration.
    </div>
    """, unsafe_allow_html=True)

    links = [
        ("✉️", "Email",    "sahoo.anki@northeastern.edu",  "mailto:sahoo.anki@northeastern.edu"),
        ("💼", "LinkedIn", "linkedin.com/in/mrankitsahoo", "https://www.linkedin.com/in/mrankitsahoo"),
        ("🐙", "GitHub",   "github.com/Ankit-Kumar-Sahoo", "https://github.com/Ankit-Kumar-Sahoo"),
        ("📞", "Phone",    "857-746-8119",                  "tel:+18577468119"),
        ("📍", "Location", "Boston, MA",                    "#"),
    ]
    for icon, label, display, href in links:
        st.markdown(f"""
        <a href="{href}" target="_blank" class="vs-contact-link">
          <span style="font-size:18px;width:26px;text-align:center;">{icon}</span>
          <div>
            <div style="font-size:10px;color:var(--vs-muted);letter-spacing:1px;
                        text-transform:uppercase;margin-bottom:2px;
                        font-family:'JetBrains Mono',monospace;">{label}</div>
            <div style="font-size:13px;">{display}</div>
          </div>
        </a>""", unsafe_allow_html=True)

with right_col:
    st.markdown("""
    <div style="background:var(--vs-sidebar);border:1px solid var(--vs-border);
                border-radius:4px;padding:32px;border-top:2px solid var(--vs-active);
                margin-bottom:2px;">
      <div style="font-size:17px;font-weight:700;color:#f0f0f0;margin-bottom:4px;">
        Send a Message
      </div>
      <div style="font-size:12px;color:var(--vs-muted);margin-bottom:24px;">
        I'll get back to you within 24 hours.
      </div>
    </div>
    """, unsafe_allow_html=True)

    with st.form("contact_form", clear_on_submit=True):
        name    = st.text_input("Your Name")
        email   = st.text_input("Your Email")
        company = st.text_input("Company / Organization (optional)")
        subject = st.selectbox("Subject", [
            "Internship / Co-op Opportunity",
            "Full-time Role",
            "Project Collaboration",
            "Just saying hi 👋",
            "Other",
        ])
        message = st.text_area("Message", height=140,
                               placeholder="Tell me about the opportunity or project...")
        submitted = st.form_submit_button("Send Message →", use_container_width=True, type="primary")
        if submitted:
            if name and email and message:
                st.success(f"✅  Thanks {name}! Message received. I'll be in touch at {email} shortly.")
                st.balloons()
            else:
                st.error("Please fill in Name, Email, and Message.")

    st.markdown("<br>", unsafe_allow_html=True)

    resume_path = os.path.join(os.path.dirname(__file__), "..", "assets", "resume.pdf")
    st.markdown("""
    <div style="background:rgba(0,122,204,0.07);border:1px solid rgba(0,122,204,0.2);
                border-radius:4px;padding:20px;text-align:center;margin-bottom:12px;">
      <div style="font-size:26px;margin-bottom:8px;">📄</div>
      <div style="font-size:15px;font-weight:600;color:#f0f0f0;margin-bottom:4px;">Download Resume</div>
      <div style="font-size:12px;color:var(--vs-muted);">Full PDF with detailed experience &amp; projects</div>
    </div>""", unsafe_allow_html=True)

    if os.path.exists(resume_path):
        with open(resume_path, "rb") as f:
            st.download_button("⬇️  Download Resume (PDF)", data=f.read(),
                               file_name="Ankit_Kumar_Sahoo_Resume.pdf",
                               mime="application/pdf", use_container_width=True)
    else:
        st.info("📎 Drop your resume PDF at assets/resume.pdf to enable the download button.")

st.markdown('</div>', unsafe_allow_html=True)
