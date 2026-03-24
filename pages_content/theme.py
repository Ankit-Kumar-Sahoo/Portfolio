COMMON_CSS = """
/* btn-primary white */

/* Fix Streamlit primary button text to white */
.stButton > button[kind="primary"], 
button[data-testid="baseButton-primary"] {
    color: #ffffff !important;
}
/* Fix ALL anchor/link colors to not be Streamlit default blue */
.stMarkdown a, .element-container a {
    color: inherit !important;
}

<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@300;400;500;600&display=swap');
:root{--bg:#181614;--bg2:#211e1b;--bg3:#2a2520;--border:#38322b;
  --text:#e8e2da;--muted:#8a7e72;--dim:#554e46;
  --accent:#d4701e;--green:#6aaa7a;--amber:#c89840;--purple:#a880cc;--teal:#50a8a0;}
.stApp{background:var(--bg)!important;color:var(--text)!important;}
* {font-family:'DM Sans',sans-serif;}
.sec-eye{font-size:11px;letter-spacing:3px;text-transform:uppercase;color:var(--accent);font-weight:600;margin-bottom:6px;}
.sec-title{font-family:'Syne',sans-serif;font-size:26px;font-weight:800;color:var(--text);margin-bottom:6px;letter-spacing:-.3px;}
.sec-sub{font-size:13px;color:var(--muted);margin-bottom:28px;max-width:560px;line-height:1.7;}
.avail{display:inline-flex;align-items:center;gap:8px;background:rgba(212,112,30,.08);
  border:1px solid rgba(212,112,30,.22);color:var(--accent);border-radius:6px;
  padding:6px 14px;font-size:12px;font-weight:600;margin-bottom:18px;width:fit-content;}
.avail-dot{width:7px;height:7px;border-radius:50%;background:var(--accent);
  animation:pulse 2s ease-in-out infinite;flex-shrink:0;display:inline-block;}
@keyframes pulse{0%,100%{opacity:1;}50%{opacity:.3;}}
.hero-name{font-family:'Syne',sans-serif;font-size:clamp(28px,4vw,54px);font-weight:800;
  line-height:1.05;letter-spacing:-1.5px;color:var(--text);margin-bottom:18px;}
.hero-name span{color:var(--accent);}
.eyebrow{font-size:11px;letter-spacing:3px;text-transform:uppercase;color:var(--accent);margin-bottom:12px;font-weight:600;}
.hero-pitch{font-size:14px;line-height:1.9;color:var(--muted);max-width:440px;margin-bottom:28px;}
.hero-pitch strong{color:var(--text);font-weight:500;}
.hero-pitch em{color:var(--accent);font-style:normal;}
.hero-links{display:flex;gap:18px;flex-wrap:wrap;margin-top:6px;}
.hero-links a{font-size:12px;color:var(--dim);text-decoration:none;border-bottom:1px solid var(--border);padding-bottom:2px;}
.hero-links a:hover{color:var(--accent);border-color:var(--accent);}
.btn-fill{display:inline-block;padding:10px 28px;background:var(--accent);color:#181614;font-size:13px;
  font-weight:600;text-decoration:none;border-radius:6px;}
.btn-fill:hover{background:#e08840;}
.exp-card{border-radius:10px;padding:22px 22px 22px 26px;margin-bottom:12px;border-left:4px solid;transition:transform .2s;}
.exp-card:hover{transform:translateX(3px);}
.exp-co{font-size:10px;letter-spacing:1.5px;text-transform:uppercase;font-weight:700;margin-bottom:4px;}
.exp-role{font-family:'Syne',sans-serif;font-size:17px;font-weight:700;color:var(--text);}
.exp-top{display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:8px;margin-bottom:12px;}
.exp-date{font-size:11px;color:var(--muted);background:var(--bg3);border:1px solid var(--border);border-radius:6px;padding:3px 12px;}
.bullet{font-size:13px;line-height:1.8;color:var(--muted);padding:2px 0 2px 16px;position:relative;}
.bullet::before{content:'›';position:absolute;left:0;color:var(--accent);font-size:15px;line-height:1.5;}
.bullet strong{color:var(--text);font-weight:500;}
.sk-tags{display:flex;flex-wrap:wrap;gap:5px;margin-top:10px;}
.sk-tag{font-size:11px;padding:3px 10px;border-radius:20px;font-weight:500;}
.proj-card{border-radius:10px;padding:24px 28px;margin-bottom:18px;border-left:4px solid;transition:transform .2s;}
.proj-card:hover{transform:translateX(4px);}
.proj-title{font-family:'Syne',sans-serif;font-size:16px;font-weight:700;margin-bottom:4px;}
.proj-org{font-size:11px;letter-spacing:1px;text-transform:uppercase;color:var(--muted);margin-bottom:2px;}
.proj-lbl{font-size:10px;letter-spacing:1.5px;text-transform:uppercase;font-weight:600;margin-bottom:5px;margin-top:12px;}
.proj-txt{font-size:13px;line-height:1.8;color:var(--muted);}
.impact-box{border-radius:8px;padding:12px 14px;margin-top:12px;}
.impact-bull{font-size:13px;line-height:1.75;padding:3px 0 3px 18px;position:relative;font-weight:500;}
.impact-bull::before{content:'✓';position:absolute;left:0;font-size:12px;line-height:1.8;}
.badge{font-size:11px;padding:3px 10px;border-radius:20px;font-weight:500;display:inline-block;margin:2px;}
.sk-group{background:var(--bg2);border:1px solid var(--border);border-radius:10px;padding:18px;}
.sk-gtitle{font-size:11px;letter-spacing:1px;text-transform:uppercase;font-weight:700;
  margin-bottom:10px;padding-bottom:8px;border-bottom:1px solid var(--border);}
.sk-badge{font-size:11px;padding:3px 10px;border-radius:20px;display:inline-block;margin:2px;font-weight:500;}
.edu-card{background:var(--bg2);border:1px solid var(--border);border-radius:10px;padding:18px;border-top:2px solid var(--accent);}
.gpa{display:inline-block;padding:3px 12px;background:rgba(212,112,30,.1);border:1px solid rgba(212,112,30,.25);
  color:var(--accent);border-radius:20px;font-size:11px;font-weight:700;margin-top:8px;}
.cert-card{background:var(--bg2);border:1px solid var(--border);border-radius:8px;padding:10px;
  display:flex;align-items:center;gap:10px;}
.c-link{display:flex;align-items:center;gap:12px;padding:11px 13px;background:var(--bg2);
  border:1px solid var(--border);border-radius:8px;text-decoration:none;color:var(--text);
  font-size:13px;margin-bottom:8px;transition:all .2s;}
.c-link:hover{border-color:var(--accent);color:var(--accent);}
.repo-card{background:var(--bg2);border:1px solid var(--border);border-radius:10px;padding:18px;
  border-top:2px solid var(--accent);margin-bottom:14px;}
.repo-name{font-family:'Syne',sans-serif;font-size:15px;font-weight:700;color:var(--accent);margin-bottom:6px;}
.repo-desc{font-size:13px;color:var(--muted);line-height:1.6;margin-bottom:10px;}
.repo-link{font-size:12px;color:var(--accent);text-decoration:none;font-weight:500;
  padding:4px 12px;background:rgba(212,112,30,.1);border:1px solid rgba(212,112,30,.25);border-radius:6px;}
.contact-photo{border-radius:10px;border:1px solid var(--border);}
</style>
"""

def section_header(eye, title, sub=""):
    html = f'<div class="sec-eye">{eye}</div><div class="sec-title">{title}</div>'
    if sub:
        html += f'<div class="sec-sub">{sub}</div>'
    return html

def exp_card(color, company, role, date, bullets, skills):
    btags = "".join([f'<span class="sk-tag" style="background:{color}0f;border:1px solid {color}28;color:{color};">{s}</span>' for s in skills])
    bhtml = "".join([f'<div class="bullet">{b}</div>' for b in bullets])
    return f"""<div class="exp-card" style="background:{color}06;border-left-color:{color};">
    <div class="exp-top">
      <div><div class="exp-co" style="color:{color};">{company}</div><div class="exp-role">{role}</div></div>
      <div class="exp-date">{date}</div>
    </div>{bhtml}<div class="sk-tags">{btags}</div></div>"""

def proj_card(color, title, org, date, problem, approach, impacts, stack, link=None):
    badges = "".join([f'<span class="badge" style="background:{color}18;border:1px solid {color}30;color:{color};">{s}</span>' for s in stack])
    bulls  = "".join([f'<div class="impact-bull" style="color:{color};">{i}</div>' for i in impacts])
    lnk    = f'<a href="{link}" target="_blank" style="font-size:12px;color:{color};text-decoration:none;font-weight:500;">View on GitHub →</a>' if link else ''
    return f"""<div class="proj-card" style="background:{color}08;border-left-color:{color};">
  <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:8px;margin-bottom:4px;">
    <div class="proj-title" style="color:{color};">{title}</div>{lnk}
  </div>
  <div class="proj-org">{org} · {date}</div>
  <div class="proj-lbl" style="color:{color};">The Problem</div><div class="proj-txt">{problem}</div>
  <div class="proj-lbl" style="color:{color};">Approach</div><div class="proj-txt">{approach}</div>
  <div class="impact-box" style="background:{color}07;border:1px solid {color}22;">
    <div class="proj-lbl" style="color:{color};margin-top:0;">Business Impact</div>{bulls}
  </div>
  <div style="margin-top:12px;">{badges}</div>
</div>"""

def sk_group(title, color, skills):
    badges = "".join([f'<span class="sk-badge" style="background:{color}0f;border:1px solid {color}28;color:{color};">{s}</span>' for s in skills])
    return f'<div class="sk-group"><div class="sk-gtitle" style="color:{color};">{title}</div><div>{badges}</div></div>'
