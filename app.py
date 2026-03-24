import streamlit as st

st.set_page_config(
    page_title="Ankit Kumar Sahoo",
    page_icon="A",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@300;400;500;600&display=swap');

.stApp { background:#181614 !important; color:#e8e2da !important; }
.main .block-container { padding:0 !important; max-width:100% !important; }
#MainMenu, footer, header, .stDeployButton { display:none !important; }
[data-testid="stSidebar"] { display:none !important; }
[data-testid="collapsedControl"] { display:none !important; }
[data-testid="stStatusWidget"] { display:none !important; }
div[data-testid="stVerticalBlock"] { gap:0 !important; }

/* NAV BAR - target the first horizontal block */
div[data-testid="stHorizontalBlock"]:first-of-type {
    background: #181614 !important;
    border-bottom: 1px solid #38322b !important;
    padding: 6px 32px !important;
    align-items: center !important;
    min-height: 52px !important;
    max-height: 52px !important;
}

/* Nav buttons */
div[data-testid="stHorizontalBlock"]:first-of-type .stButton > button {
    background: none !important;
    border: none !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    color: #8a7e72 !important;
    padding: 6px 14px !important;
    border-radius: 6px !important;
    width: 100% !important;
    box-shadow: none !important;
    line-height: 1.3 !important;
    min-height: unset !important;
    height: auto !important;
}
div[data-testid="stHorizontalBlock"]:first-of-type .stButton > button:hover {
    background: rgba(212,112,30,.08) !important;
    color: #e8e2da !important;
}
div[data-testid="stHorizontalBlock"]:first-of-type .stButton > button:focus {
    box-shadow: none !important; outline: none !important;
}

/* Fix Streamlit default link color everywhere */
a { color: inherit !important; text-decoration: none !important; }
.stMarkdown a { color: inherit !important; }
</style>
""", unsafe_allow_html=True)

if 'page' not in st.session_state:
    st.session_state.page = 'Home'

PAGES = ['Home', 'Experience', 'Projects', 'Skills', 'GitHub', 'Contact']

# ── NAV ──────────────────────────────────────────────────────────────────────
col_logo, col_gap, *nav_cols = st.columns([1.8, 0.2] + [1]*6)

with col_logo:
    st.markdown(
        '<p style="font-family:Syne,sans-serif;font-size:17px;font-weight:800;'
        'color:#e8e2da;margin:0;padding:4px 0;line-height:1.2;">'
        'AK<span style="color:#d4701e;">S</span></p>',
        unsafe_allow_html=True
    )

page = st.session_state.page

for col, label in zip(nav_cols, PAGES):
    with col:
        is_active = page == label
        if is_active:
            st.markdown(
                f'<style>'
                f'div[data-testid="stHorizontalBlock"]:first-of-type '
                f'div[data-testid="stColumn"]:nth-child({PAGES.index(label)+3}) '
                f'.stButton > button {{'
                f'background:rgba(212,112,30,.12) !important;'
                f'color:#d4701e !important;}}'
                f'</style>',
                unsafe_allow_html=True
            )
        if st.button(label, key=f"nav_{label}"):
            st.session_state.page = label
            st.rerun()

st.markdown('<div style="height:1px;background:#38322b;margin-bottom:0;"></div>', unsafe_allow_html=True)

# ── PAGES ────────────────────────────────────────────────────────────────────
if page == 'Home':
    import pages_content.home as p; p.show()
elif page == 'Experience':
    import pages_content.experience as p; p.show()
elif page == 'Projects':
    import pages_content.projects as p; p.show()
elif page == 'Skills':
    import pages_content.skills as p; p.show()
elif page == 'GitHub':
    import pages_content.github as p; p.show()
elif page == 'Contact':
    import pages_content.contact as p; p.show()
