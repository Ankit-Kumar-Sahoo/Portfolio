import streamlit as st
import requests
import base64
import re
from datetime import datetime, timezone
from pages_content.theme import COMMON_CSS, section_header

LANG_COLS = {
    'Python':'#3572A5','JavaScript':'#f1e05a','TypeScript':'#2b7489',
    'Jupyter Notebook':'#DA5B0B','SQL':'#e38c00','HTML':'#e34c26',
    'CSS':'#563d7c','Java':'#b07219','Shell':'#89e051','R':'#198CE7','C++':'#f34b7d'
}

def readme_summary(readme_b64, max_chars=200):
    """Decode README base64, strip markdown, return plain-text summary."""
    try:
        text = base64.b64decode(readme_b64).decode('utf-8', errors='ignore')
        # Strip markdown: headers, badges, links, HTML, code blocks
        text = re.sub(r'```[\s\S]*?```', '', text)       # code blocks
        text = re.sub(r'`[^`]+`', '', text)              # inline code
        text = re.sub(r'!\[.*?\]\(.*?\)', '', text)      # images
        text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)  # links → text
        text = re.sub(r'<[^>]+>', '', text)              # HTML tags
        text = re.sub(r'#+\s*', '', text)                # headers
        text = re.sub(r'\*{1,2}([^*]+)\*{1,2}', r'\1', text)  # bold/italic
        text = re.sub(r'^\s*[-*|>]\s*', '', text, flags=re.MULTILINE)  # bullets/tables
        text = re.sub(r'\n{2,}', ' ', text)              # newlines → space
        text = re.sub(r'\s{2,}', ' ', text)              # multiple spaces
        text = text.strip()
        # Return first meaningful sentence(s) up to max_chars
        if len(text) > max_chars:
            cut = text[:max_chars].rfind(' ')
            text = text[:cut] + '…' if cut > 50 else text[:max_chars] + '…'
        return text if len(text) > 20 else None
    except:
        return None

@st.cache_data(ttl=3600)
def fetch_repos():
    try:
        res = requests.get(
            'https://api.github.com/users/Ankit-Kumar-Sahoo/repos?per_page=100&sort=updated',
            headers={'Accept': 'application/vnd.github.v3+json'},
            timeout=10
        )
        if res.status_code != 200:
            return None, f"GitHub API returned {res.status_code}"

        repos = res.json()
        cutoff = datetime.now(timezone.utc)
        from dateutil.relativedelta import relativedelta
        cutoff = cutoff - relativedelta(years=1)

        recent = [r for r in repos if not r.get('fork') and
                  datetime.fromisoformat(r['updated_at'].replace('Z', '+00:00')) >= cutoff]

        valid = []
        for repo in recent:
            try:
                rr = requests.get(
                    f"https://api.github.com/repos/Ankit-Kumar-Sahoo/{repo['name']}/readme",
                    headers={'Accept': 'application/vnd.github.v3+json'},
                    timeout=5
                )
                if rr.status_code == 200:
                    rd = rr.json()
                    summary = readme_summary(rd.get('content', ''))
                    repo['readme_summary'] = summary
                    valid.append(repo)
            except:
                pass
        return valid, None
    except Exception as e:
        return None, str(e)

def show():
    # Remove top padding entirely
    st.markdown("""
    <style>
    .main .block-container { padding-top:0 !important; }
    div[data-testid="stVerticalBlock"] > div:first-child { padding-top:0 !important; }
    </style>
    """ + COMMON_CSS, unsafe_allow_html=True)

    st.markdown('<div style="padding:24px 5% 60px;">', unsafe_allow_html=True)
    st.markdown(section_header("Open Source", "GitHub Repositories",
        "Public repos with README files updated in the last 12 months — fetched live. Push to GitHub and it appears here automatically."),
        unsafe_allow_html=True)

    with st.spinner("Fetching repositories from GitHub..."):
        repos, error = fetch_repos()

    if error or repos is None:
        st.markdown(f"""<div style="padding:30px;background:#211e1b;border:1px solid #38322b;
          border-radius:10px;text-align:center;">
          <div style="font-size:13px;color:#8a7e72;margin-bottom:14px;">Could not fetch from GitHub API: {error}</div>
          <a href="https://github.com/Ankit-Kumar-Sahoo?tab=repositories" target="_blank"
             style="padding:9px 20px;background:#d4701e;color:#ffffff;font-size:13px;font-weight:600;text-decoration:none;border-radius:6px;">
            View All on GitHub →
          </a>
        </div>""", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        return

    if not repos:
        st.info("No repositories found matching the criteria.")
        st.markdown('</div>', unsafe_allow_html=True)
        return

    st.markdown(f'<div style="font-size:12px;color:#554e46;margin-bottom:20px;">'
                f'Showing {len(repos)} repos with README files updated in last 12 months</div>',
                unsafe_allow_html=True)

    cols = st.columns(3, gap="small")
    for i, repo in enumerate(repos):
        with cols[i % 3]:
            upd   = datetime.fromisoformat(repo['updated_at'].replace('Z', '+00:00')).strftime('%b %Y')
            summary = repo.get('readme_summary') or '<span style="font-style:italic;color:#554e46;">No summary available</span>'
            stars = (f'<span style="font-size:11px;color:#c89840;">★ {repo["stargazers_count"]}</span>'
                     if repo.get('stargazers_count', 0) > 0 else '')
            lang  = repo.get('language', '')
            col   = LANG_COLS.get(lang, '#8a7e72')
            lang_badge = (f'<span style="font-size:11px;padding:2px 9px;border-radius:20px;'
                          f'background:{col}18;border:1px solid {col}30;color:{col};font-weight:500;">{lang}</span>'
                          if lang else '')

            st.markdown(f"""<div class="repo-card">
              <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:8px;">
                <div class="repo-name">{repo['name'].replace('-', ' ')}</div>{stars}
              </div>
              <div class="repo-desc">{summary}</div>
              <div style="margin-bottom:12px;">{lang_badge}</div>
              <div style="display:flex;justify-content:space-between;align-items:center;margin-top:auto;">
                <span style="font-size:11px;color:#554e46;">Updated {upd}</span>
                <a href="{repo['html_url']}" target="_blank" class="repo-link">View →</a>
              </div>
            </div>
            <div style="height:10px;"></div>""", unsafe_allow_html=True)

    st.markdown(f"""<div style="margin-top:20px;padding:18px 20px;background:#211e1b;border:1px solid #38322b;
      border-radius:10px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px;">
      <div>
        <div style="font-size:13px;font-weight:600;color:#e8e2da;margin-bottom:3px;">All repositories on GitHub</div>
        <div style="font-size:12px;color:#8a7e72;">{len(repos)} repos shown · auto-updates when you push</div>
      </div>
      <a href="https://github.com/Ankit-Kumar-Sahoo?tab=repositories" target="_blank"
         style="padding:9px 20px;background:#d4701e;color:#ffffff;font-size:13px;
         font-weight:600;text-decoration:none;border-radius:6px;">
        View All on GitHub →
      </a>
    </div>""", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
