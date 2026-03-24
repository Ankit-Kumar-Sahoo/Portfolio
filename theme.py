"""Shared VS Code theme CSS injected on every page."""

VSCODE_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;500;600&family=Inter:wght@300;400;500;600&display=swap');

/* ── VS CODE PALETTE ─────────────────────────────────────────
   Activity Bar  #333333
   Sidebar       #252526
   Editor        #1e1e1e
   Editor Group  #2d2d2d
   Tab Active    #1e1e1e
   Tab Inactive  #2d2d30
   Status Bar    #007acc
   Line Nums     #858585
   Text          #d4d4d4
   Keyword       #569cd6
   String        #ce9178
   Function      #dcdcaa
   Comment       #6a9955
   Type          #4ec9b0
──────────────────────────────────────────────────────────── */

:root {
  --vs-bg:        #1e1e1e;
  --vs-sidebar:   #252526;
  --vs-tabbar:    #2d2d30;
  --vs-border:    #3c3c3c;
  --vs-active:    #007acc;
  --vs-text:      #d4d4d4;
  --vs-muted:     #858585;
  --vs-keyword:   #569cd6;
  --vs-string:    #ce9178;
  --vs-func:      #dcdcaa;
  --vs-comment:   #6a9955;
  --vs-type:      #4ec9b0;
  --vs-number:    #b5cea8;
  --vs-status:    #007acc;
}

html, body, [class*="css"] {
  font-family: 'Inter', sans-serif;
  font-size: 14px;
}
.stApp { background: var(--vs-bg) !important; color: var(--vs-text); }
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 0 !important; max-width: 100% !important; }

/* ── SCROLLBAR ── */
::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-track { background: var(--vs-bg); }
::-webkit-scrollbar-thumb { background: var(--vs-border); border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: var(--vs-muted); }

/* ── NAV (looks like VS Code title bar + tab bar) ── */
.vs-nav {
  position: sticky; top: 0; z-index: 999;
  background: var(--vs-tabbar);
  border-bottom: 1px solid var(--vs-border);
  display: flex; align-items: stretch; justify-content: space-between;
}
.vs-nav-logo {
  font-family: 'JetBrains Mono', monospace;
  font-size: 12px; font-weight: 500;
  color: var(--vs-text); padding: 0 20px;
  display: flex; align-items: center; gap: 8px;
  border-right: 1px solid var(--vs-border);
  letter-spacing: 0.3px;
}
.vs-nav-logo .logo-icon { color: var(--vs-active); font-size: 16px; }
.vs-tabs { display: flex; align-items: stretch; }
.vs-tab {
  font-family: 'JetBrains Mono', monospace;
  font-size: 12px; padding: 0 20px;
  display: flex; align-items: center; gap: 8px;
  color: var(--vs-muted); text-decoration: none;
  border-right: 1px solid var(--vs-border);
  border-top: 2px solid transparent;
  transition: all 0.15s;
  letter-spacing: 0.2px; min-width: 140px; justify-content: center;
  height: 42px;
}
.vs-tab:hover { background: rgba(255,255,255,.05); color: var(--vs-text); }
.vs-tab.active {
  background: var(--vs-bg); color: var(--vs-text);
  border-top-color: var(--vs-active);
}
.vs-tab .tab-dot {
  width: 7px; height: 7px; border-radius: 50%;
  background: var(--vs-muted); flex-shrink: 0;
}
.vs-tab.active .tab-dot { background: var(--vs-active); }
.vs-status-bar {
  font-family: 'JetBrains Mono', monospace; font-size: 11px;
  background: var(--vs-active); color: #fff;
  padding: 0 16px; display: flex; align-items: center; gap: 16px;
  margin-left: auto; letter-spacing: 0.3px;
}

/* ── LAYOUT: sidebar + editor ── */
.vs-layout { display: flex; min-height: calc(100vh - 42px); }

.vs-sidebar {
  width: 260px; min-width: 260px;
  background: var(--vs-sidebar);
  border-right: 1px solid var(--vs-border);
  padding: 0; overflow-y: auto;
}
.vs-sidebar-title {
  font-family: 'JetBrains Mono', monospace;
  font-size: 10px; font-weight: 600; letter-spacing: 1.5px;
  text-transform: uppercase; color: var(--vs-muted);
  padding: 12px 16px 8px; border-bottom: 1px solid var(--vs-border);
}
.vs-file-tree { padding: 8px 0; }
.vs-file-item {
  display: flex; align-items: center; gap: 8px;
  padding: 5px 16px 5px 24px;
  font-family: 'JetBrains Mono', monospace;
  font-size: 12px; color: var(--vs-text); cursor: pointer;
  transition: background 0.1s;
}
.vs-file-item:hover { background: rgba(255,255,255,.06); }
.vs-file-item.active { background: rgba(0,122,204,.2); color: #fff; }
.vs-folder-item {
  display: flex; align-items: center; gap: 6px;
  padding: 5px 16px; font-family: 'JetBrains Mono', monospace;
  font-size: 11px; font-weight: 600; letter-spacing: 0.5px;
  color: var(--vs-muted); text-transform: uppercase;
  margin-top: 8px;
}

.vs-editor { flex: 1; padding: 0; overflow-y: auto; background: var(--vs-bg); }

/* ── EDITOR CONTENT ── */
.vs-content { padding: 40px 60px 60px; max-width: 960px; }

/* ── LINE NUMBERS (decorative) ── */
.vs-line-nums {
  font-family: 'JetBrains Mono', monospace;
  font-size: 12px; color: var(--vs-muted);
  user-select: none; margin-right: 24px;
  display: inline-block; text-align: right;
  min-width: 28px; opacity: 0.6;
}

/* ── CODE COMMENT HEADERS ── */
.vs-comment {
  font-family: 'JetBrains Mono', monospace;
  font-size: 13px; color: var(--vs-comment);
  margin-bottom: 6px; display: block;
}
.vs-section-title {
  font-family: 'JetBrains Mono', monospace;
  font-size: 24px; font-weight: 600;
  color: var(--vs-func); margin-bottom: 6px; letter-spacing: -0.3px;
}
.vs-section-sub {
  font-size: 13px; color: var(--vs-muted);
  margin-bottom: 36px; font-family: 'Inter', sans-serif;
}

/* ── HERO ── */
.vs-hero-wrap {
  display: grid; grid-template-columns: 1fr 1fr;
  min-height: 100vh;
}
.vs-hero-photo { position: relative; overflow: hidden; }
.vs-hero-photo img {
  width: 100%; height: 100%;
  object-fit: cover; object-position: center top; display: block;
}
.vs-hero-photo::after {
  content: ''; position: absolute; right: 0; top: 0; bottom: 0; width: 100px;
  background: linear-gradient(270deg, #1e1e1e, transparent); pointer-events: none;
}
.vs-hero-text {
  background: var(--vs-bg);
  display: flex; flex-direction: column; justify-content: flex-end;
  padding: 60px 7% 52px;
  border-left: 1px solid var(--vs-border); position: relative;
}
.vs-hero-text::before {
  content: ''; position: absolute; inset: 0;
  background: radial-gradient(ellipse at 80% 20%, rgba(0,122,204,0.05) 0%, transparent 60%);
  pointer-events: none;
}

/* ── HERO TYPOGRAPHY ── */
.vs-hero-comment { font-family:'JetBrains Mono',monospace;font-size:13px;color:var(--vs-comment);margin-bottom:16px; }
.vs-hero-name {
  font-family: 'JetBrains Mono', monospace;
  font-size: clamp(28px, 4.5vw, 58px); font-weight: 600;
  line-height: 1.1; margin-bottom: 10px;
}
.vs-kw { color: var(--vs-keyword); }
.vs-str { color: var(--vs-string); }
.vs-fn  { color: var(--vs-func);  }
.vs-ty  { color: var(--vs-type);  }
.vs-num { color: var(--vs-number);}
.vs-hero-role {
  font-family: 'JetBrains Mono', monospace;
  font-size: 13px; color: var(--vs-type); margin-bottom: 24px;
}
.vs-hero-pitch {
  font-family: 'Inter', sans-serif;
  font-size: 14px; line-height: 1.8; color: var(--vs-muted);
  max-width: 420px; margin-bottom: 40px;
}
.vs-hero-pitch strong { color: var(--vs-text); font-weight: 500; }
.vs-cta-row { display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 44px; }
.vs-btn-fill {
  padding: 10px 24px; background: var(--vs-active); color: #fff;
  font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 500;
  text-decoration: none; border-radius: 4px; transition: all 0.2s; letter-spacing: 0.5px;
}
.vs-btn-fill:hover { background: #1a8ad4; transform: translateY(-1px); }
.vs-btn-outline {
  padding: 10px 24px; background: transparent; color: var(--vs-muted);
  border: 1px solid var(--vs-border); font-family: 'JetBrains Mono', monospace;
  font-size: 11px; text-decoration: none; border-radius: 4px;
  transition: all 0.2s; letter-spacing: 0.5px;
}
.vs-btn-outline:hover { border-color: var(--vs-active); color: var(--vs-text); }
.vs-hero-links { display: flex; gap: 20px; }
.vs-hero-links a {
  font-family: 'JetBrains Mono', monospace; font-size: 11px;
  color: #555; text-decoration: none; letter-spacing: 0.5px;
  border-bottom: 1px solid #333; padding-bottom: 2px; transition: all 0.2s;
}
.vs-hero-links a:hover { color: var(--vs-active); border-color: var(--vs-active); }

/* ── AVAILABILITY ── */
.vs-avail {
  display: inline-flex; align-items: center; gap: 8px;
  background: rgba(63,185,80,0.08); border: 1px solid rgba(63,185,80,0.2);
  color: #3fb950; border-radius: 4px; padding: 5px 12px;
  font-family: 'JetBrains Mono', monospace; font-size: 11px;
  font-weight: 500; margin-bottom: 24px; letter-spacing: 0.3px;
}
.vs-avail-dot {
  width: 7px; height: 7px; border-radius: 50%; background: #3fb950;
  animation: vs-pulse 2s ease-in-out infinite; flex-shrink: 0;
}
@keyframes vs-pulse { 0%,100%{opacity:1;} 50%{opacity:0.3;} }

/* ── STAT CARDS ── */
.vs-stat-card {
  background: var(--vs-sidebar); border: 1px solid var(--vs-border);
  border-radius: 4px; padding: 24px; text-align: center;
  border-top: 2px solid var(--vs-active);
  transition: border-color 0.2s;
}
.vs-stat-num {
  font-family: 'JetBrains Mono', monospace;
  font-size: 32px; font-weight: 600; color: var(--vs-func); line-height: 1;
}
.vs-stat-label { font-size: 11px; color: var(--vs-muted); margin-top: 6px; letter-spacing: 0.5px; }

/* ── PROJECT CARDS ── */
.vs-proj-card {
  background: var(--vs-sidebar); border: 1px solid var(--vs-border);
  border-radius: 4px; padding: 24px; margin-bottom: 14px;
  border-left: 3px solid var(--vs-active);
  transition: border-color 0.2s, background 0.2s;
}
.vs-proj-card:hover { background: #2a2a2a; border-left-color: var(--vs-type); }
.vs-proj-title {
  font-family: 'JetBrains Mono', monospace;
  font-size: 16px; font-weight: 600; color: var(--vs-func);
  margin-bottom: 14px;
}
.vs-label {
  font-family: 'JetBrains Mono', monospace;
  font-size: 10px; font-weight: 600; letter-spacing: 1.5px;
  text-transform: uppercase; margin-bottom: 5px;
}
.vs-label.keyword { color: var(--vs-keyword); }
.vs-label.string  { color: var(--vs-string); }
.vs-label.type    { color: var(--vs-type); }
.vs-label.comment { color: var(--vs-comment); }
.vs-proj-text { font-size: 13px; line-height: 1.75; color: var(--vs-muted); margin-bottom: 14px; }
.vs-impact-box {
  background: rgba(106,153,85,0.08); border: 1px solid rgba(106,153,85,0.2);
  border-radius: 4px; padding: 12px 16px; margin-bottom: 16px;
}
.vs-impact-text { font-size: 13px; color: var(--vs-text); line-height: 1.7; font-weight: 500; }
.vs-badge {
  display: inline-block; padding: 3px 10px; margin: 2px;
  background: rgba(86,156,214,0.1); border: 1px solid rgba(86,156,214,0.2);
  color: var(--vs-keyword); border-radius: 3px; font-family: 'JetBrains Mono', monospace;
  font-size: 10px; letter-spacing: 0.3px;
}
.vs-gh-link {
  font-family: 'JetBrains Mono', monospace; font-size: 11px;
  color: var(--vs-active); text-decoration: none; letter-spacing: 0.5px;
  transition: color 0.2s;
}
.vs-gh-link:hover { color: var(--vs-type); }

/* ── SKILL GROUPS ── */
.vs-skill-group {
  background: var(--vs-sidebar); border: 1px solid var(--vs-border);
  border-radius: 4px; padding: 20px; margin-bottom: 12px;
}
.vs-skill-group-title {
  font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 600;
  letter-spacing: 1px; text-transform: uppercase; color: var(--vs-func);
  margin-bottom: 12px; padding-bottom: 8px; border-bottom: 1px solid var(--vs-border);
}

/* ── EXPERIENCE CARDS ── */
.vs-exp-card {
  background: var(--vs-sidebar); border: 1px solid var(--vs-border);
  border-radius: 4px; padding: 24px 24px 24px 28px;
  position: relative; margin-bottom: 12px; transition: border-color 0.2s;
}
.vs-exp-card::before {
  content: ''; position: absolute; left: 0; top: 0; bottom: 0;
  width: 3px; border-radius: 3px 0 0 3px; background: var(--vs-active);
}
.vs-exp-card:hover { border-color: rgba(0,122,204,0.4); background: #272727; }
.vs-exp-company {
  font-family: 'JetBrains Mono', monospace; font-size: 10px;
  letter-spacing: 1.5px; text-transform: uppercase; color: var(--vs-type); margin-bottom: 4px;
}
.vs-exp-role {
  font-family: 'JetBrains Mono', monospace; font-size: 17px;
  font-weight: 600; color: var(--vs-func); margin-bottom: 4px;
}
.vs-exp-date { font-size: 11px; color: #555; margin-bottom: 16px; font-family: 'JetBrains Mono', monospace; }
.vs-bullet { font-size: 13px; line-height: 1.75; color: var(--vs-muted);
             padding: 3px 0 3px 18px; position: relative; }
.vs-bullet::before { content: '//'; position: absolute; left: 0; color: var(--vs-comment);
                     font-family: 'JetBrains Mono', monospace; font-size: 11px; line-height: 1.8; }
.vs-bullet strong { color: var(--vs-text); font-weight: 500; }

/* ── CONTACT ── */
.vs-contact-link {
  display: flex; align-items: center; gap: 14px; padding: 14px 16px;
  background: var(--vs-sidebar); border: 1px solid var(--vs-border);
  border-radius: 4px; text-decoration: none; color: var(--vs-text);
  font-size: 13px; font-weight: 500; margin-bottom: 8px; transition: all 0.2s;
}
.vs-contact-link:hover { border-color: var(--vs-active); color: var(--vs-active); transform: translateX(4px); }

/* ── INPUT FIELDS ── */
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea {
  background: var(--vs-sidebar) !important; border: 1px solid var(--vs-border) !important;
  color: var(--vs-text) !important; border-radius: 4px !important;
  font-family: 'JetBrains Mono', monospace !important; font-size: 13px !important;
}
div[data-testid="stTextInput"] input:focus,
div[data-testid="stTextArea"] textarea:focus {
  border-color: var(--vs-active) !important;
  box-shadow: 0 0 0 1px rgba(0,122,204,0.2) !important;
}
div[data-testid="stTextInput"] label,
div[data-testid="stTextArea"] label,
div[data-testid="stSelectbox"] label {
  color: var(--vs-muted) !important; font-size: 11px !important;
  font-family: 'JetBrains Mono', monospace !important; letter-spacing: 0.5px !important;
}
div[data-testid="stSelectbox"] > div > div {
  background: var(--vs-sidebar) !important; border: 1px solid var(--vs-border) !important;
  color: var(--vs-text) !important; border-radius: 4px !important;
}
.stButton > button {
  background: var(--vs-active) !important; color: #fff !important;
  border: none !important; border-radius: 4px !important;
  font-family: 'JetBrains Mono', monospace !important;
  font-size: 12px !important; font-weight: 500 !important;
}
.stButton > button:hover { background: #1a8ad4 !important; }

/* ── CERTIFICATIONS ── */
.vs-cert {
  display: flex; align-items: center; gap: 12px; padding: 10px 14px;
  background: var(--vs-sidebar); border: 1px solid var(--vs-border);
  border-radius: 4px; margin-bottom: 8px;
}
.vs-cert-name { font-family: 'JetBrains Mono', monospace; font-size: 12px; color: var(--vs-text); }
.vs-cert-status { font-size: 11px; margin-top: 2px; font-family: 'JetBrains Mono', monospace; }
.vs-cert-done { color: #3fb950; }
.vs-cert-wip  { color: var(--vs-string); }

/* ── EDU CARDS ── */
.vs-edu-card {
  background: var(--vs-sidebar); border: 1px solid var(--vs-border);
  border-radius: 4px; padding: 22px; margin-bottom: 12px;
  border-top: 2px solid var(--vs-active);
}
.vs-gpa {
  display: inline-block; padding: 3px 10px;
  background: rgba(63,185,80,0.1); border: 1px solid rgba(63,185,80,0.25);
  color: #3fb950; border-radius: 3px; font-family: 'JetBrains Mono', monospace;
  font-size: 11px; font-weight: 600; margin-top: 10px;
}

/* ── DIVIDER ── */
.vs-divider { border: none; border-top: 1px solid var(--vs-border); margin: 36px 0; }

@media(max-width:768px){
  .vs-hero-wrap { grid-template-columns: 1fr; }
  .vs-hero-photo { height: 50vh; }
  .vs-sidebar { display: none; }
  .vs-tabs { display: none; }
  .vs-content { padding: 24px; }
}
</style>
"""

NAV_HTML = """
<div class="vs-nav">
  <div class="vs-nav-logo">
    <span class="logo-icon">⬡</span> portfolio.py
  </div>
  <div class="vs-tabs">
    <a class="vs-tab {home_active}" href="/"><span class="tab-dot"></span>home.py</a>
    <a class="vs-tab {proj_active}" href="/Projects"><span class="tab-dot"></span>projects.py</a>
    <a class="vs-tab {skill_active}" href="/Skills"><span class="tab-dot"></span>skills.py</a>
    <a class="vs-tab {exp_active}" href="/Experience"><span class="tab-dot"></span>experience.py</a>
    <a class="vs-tab {cont_active}" href="/Contact"><span class="tab-dot"></span>contact.py</a>
  </div>
  <div class="vs-status-bar">
    ⎇ main &nbsp;|&nbsp; Python 3.11 &nbsp;|&nbsp; Boston, MA
  </div>
</div>
"""

def nav(active="home"):
    flags = dict(home_active="", proj_active="", skill_active="", exp_active="", cont_active="")
    flags[f"{active}_active"] = "active"
    return NAV_HTML.format(**flags)
