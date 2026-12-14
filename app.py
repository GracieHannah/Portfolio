from pathlib import Path
from html import escape
from math import sin
from base64 import b64encode

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Gracie Schmidt — Data Science & Growth Analytics",
    page_icon="✳",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT = Path(__file__).resolve().parent
GITHUB = "https://github.com/GracieHannah"
LINKEDIN = "https://www.linkedin.com/in/gracehannahschmidt/"
RESUME = "https://docs.google.com/document/d/1mH454hDdVzIUEWgw1q2sBCCZSCvMqSA2yLJxfeHOrKo/edit"
EMAIL = "graciehannahschmidt@gmail.com"
ACCENT = "#C5E8AB"
MUTED = "#A8B3B0"

# ---------------------------- Visual system ----------------------------
st.markdown("""
<style>
:root {color-scheme:dark;}
.stApp, [data-testid="stAppViewContainer"] {background:#101715;color:#F2F5EE;}
[data-testid="stHeader"] {background:rgba(16,23,21,.96);}
/* UPDATED 1: header spacing, including Streamlit toolbar */
.block-container {max-width:1120px;padding:5rem 2rem 3.5rem;}
.stApp h1,.stApp h2,.stApp h3,.stApp h4 {color:#F2F5EE;letter-spacing:-.035em;}
[data-testid="stMarkdownContainer"] p,[data-testid="stMarkdownContainer"] li {color:#D1DAD3;}
[data-testid="stCaptionContainer"] p {color:#A8B3B0;}
.stApp a {color:#C5E8AB;text-decoration:none;}
.stApp a:hover {text-decoration:underline;}
.site-nav {display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;
 padding:0 0 20px;border-bottom:1px solid #34403A;}
.wordmark {font-size:.82rem;letter-spacing:.13em;font-weight:700;color:#B8C4BB;}
.navlinks {display:flex;gap:20px;flex-wrap:wrap;font-size:.9rem;}
.navlinks a {color:#D1DAD3;}
/* UPDATED 2: compact introduction and subtle data-inspired artwork */
.hero {padding:32px 0 26px;position:relative;display:grid;grid-template-columns:minmax(0,1.65fr) minmax(0,1fr);gap:30px;align-items:center;}
.kicker {color:#C5E8AB;font-size:.75rem;letter-spacing:.12em;font-weight:700;text-transform:uppercase;}
.stApp .hero h1 {font-size:clamp(2rem,4.3vw,3.45rem);line-height:1.13;margin:12px 0 5px;
 letter-spacing:-.045em;font-weight:760;padding:0;overflow-wrap:normal;}
.hero .tagline {color:#C5E8AB;font-size:clamp(1.13rem,2.1vw,1.65rem);font-weight:500;line-height:1.35;margin:0 0 15px;}
.hero p {font-size:1.04rem;line-height:1.65;max-width:660px;color:#C2CDC5;margin:0 0 22px;}
.hero-art {position:relative;min-width:0;isolation:isolate;}
.hero-art::before {content:"";position:absolute;inset:10% 5%;z-index:-1;background:radial-gradient(ellipse,rgba(153,196,181,.13),transparent 68%);}
.hero-art svg {width:100%;height:auto;display:block;animation:drift 9s ease-in-out infinite;}
@keyframes drift {0%,100% {transform:translateY(0);} 50% {transform:translateY(-5px);}}
.hero-links {display:flex;flex-wrap:wrap;gap:10px;}
.hero-links a {display:inline-block;padding:12px 19px;border:1px solid #526459;border-radius:7px;
 font-weight:650;font-size:.92rem;color:#F2F5EE;}
.hero-links .primary {background:#C5E8AB;border-color:#C5E8AB;color:#142014;}
.hero-links a:hover {text-decoration:none;filter:brightness(1.1);}
.stats {display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;padding:24px 0;
 border-top:1px solid #34403A;border-bottom:1px solid #34403A;margin-bottom:46px;}
.stat-value {font-size:clamp(1.6rem,4vw,2.6rem);font-weight:760;letter-spacing:-.045em;color:#F2F5EE;}
.stat-label {font-size:.86rem;color:#B8C4BB;line-height:1.4;}
.section-intro {max-width:760px;margin-bottom:20px;}
.section-intro h2 {font-size:clamp(1.8rem,4vw,2.65rem);margin:8px 0;}
.section-intro p {color:#B8C4BB;line-height:1.65;margin:0;}
.case-grid {display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:18px 0 32px;}
/* UPDATED 3: visual project cards with native expandable case studies */
.case-card {display:flex;flex-direction:column;min-width:0;background:#18221D;border:1px solid #34443A;
 border-radius:16px;overflow:hidden;transition:border-color .18s ease,transform .18s ease,box-shadow .18s ease;}
.case-card:hover,.case-card:focus-within {border-color:#76916F;transform:translateY(-3px);box-shadow:0 12px 30px #0003;}
.case-visual {border-bottom:1px solid #34443A;overflow:hidden;}
.case-visual svg {display:block;width:100%;height:auto;}
.case-content {padding:22px;display:flex;flex-direction:column;flex:1;}
.case-detail {border-top:1px solid #34443A;margin-top:14px;padding-top:12px;}
.case-detail summary {cursor:pointer;color:#C5E8AB;font-size:.9rem;font-weight:650;list-style-position:inside;}
.case-detail[open] summary {margin-bottom:12px;}
.case-detail p {margin-bottom:10px;}
.case-detail summary:focus-visible,.stApp a:focus-visible {outline:2px solid #C5E8AB;outline-offset:4px;}
[id] {scroll-margin-top:5rem;}
.case-meta {font-size:.72rem;text-transform:uppercase;letter-spacing:.10em;color:#B8C4BB;font-weight:650;}
.case-card h3 {font-size:1.55rem;line-height:1.2;margin:12px 0 14px;}
.case-number {font-size:2rem;letter-spacing:-.045em;font-weight:750;color:#C5E8AB;line-height:1.15;}
.case-measure {font-size:.82rem;color:#B8C4BB;margin:4px 0 16px;}
.case-card p {font-size:.96rem;line-height:1.58;color:#D3DCD5;margin:0 0 12px;}
.case-card p strong {color:#F2F5EE;}
.tags {display:flex;gap:6px;flex-wrap:wrap;margin-top:auto;padding-top:10px;}
.tag {color:#CED8CF;border:1px solid #46564B;border-radius:4px;padding:3px 8px;font-size:.72rem;}
.case-links {display:flex;gap:16px;flex-wrap:wrap;margin-top:17px;font-size:.87rem;font-weight:650;}
.case-links a {color:#C5E8AB;}
.other-list {display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 24px;margin:10px 0 28px;}
.other-item {padding:16px 0;border-bottom:1px solid #34403A;}
.other-item strong {display:block;color:#F2F5EE;font-size:1.03rem;margin-bottom:5px;}
.other-item p {color:#B8C4BB;font-size:.88rem;line-height:1.5;margin:0 0 6px;}
.about {display:grid;grid-template-columns:1.5fr 1fr;gap:32px;padding:30px 0;border-top:1px solid #34403A;}
.about p {line-height:1.7;color:#C2CDC5;}
.about h2 {font-size:2rem;margin:8px 0 16px;}
.about h3 {font-size:1.05rem;margin:0 0 8px;}
.about-side {background:#18221D;border:1px solid #34443A;border-radius:12px;padding:24px;align-self:start;}
.about-photo {display:block;width:100%;max-height:230px;object-fit:cover;border-radius:8px;margin:0 0 18px;}
.contact {background:#C5E8AB;color:#152116;border-radius:12px;padding:30px;margin:20px 0;}
.contact h2 {color:#152116!important;margin:0 0 10px;font-size:2rem;}
.contact p {color:#243725!important;max-width:700px;}
.contact a {color:#152116!important;text-decoration:underline;font-weight:700;margin-right:18px;display:inline-block;}
.footer {color:#A8B3B0;font-size:.78rem;margin-top:26px;border-top:1px solid #34403A;padding-top:18px;}
[data-testid="stExpander"] {border:1px solid #34443A!important;border-radius:8px;background:#18221D;}
[data-testid="stExpander"] summary,[data-testid="stExpander"] summary p {color:#F2F5EE!important;}
[data-testid="stWidgetLabel"] p,[data-testid="stRadio"] label {color:#D1DAD3!important;}
[data-baseweb="select"] > div {background:#202C24!important;border-color:#526459!important;color:#F2F5EE!important;}
[data-testid="stDownloadButton"] button {background:#26362A;color:#F2F5EE;border:1px solid #637A60;}
[data-testid="stDownloadButton"] button:hover {color:#C5E8AB;border-color:#C5E8AB;}
@media(max-width:700px) {
 .block-container {padding:4.5rem 1rem 2rem;}
 .hero {padding:24px 0;grid-template-columns:1fr;gap:8px;}
 .hero-art {display:none;}
 .case-grid,.other-list,.about {grid-template-columns:1fr;}
 .case-content {padding:18px;}
 .stats {gap:10px;}
 .navlinks {gap:12px;}
 .about {gap:12px;}
}
@media(prefers-reduced-motion:reduce) {* {transition:none!important;animation:none!important;scroll-behavior:auto!important;}}
</style>
""", unsafe_allow_html=True)


def html(markup):
    st.markdown(markup, unsafe_allow_html=True)


def tags(items):
    return '<div class="tags">' + ''.join(f'<span class="tag">{escape(x)}</span>' for x in items) + '</div>'


def section(anchor, label, title, description=""):
    html(f'<div id="{anchor}" class="section-intro"><div class="kicker">{escape(label)}</div>'
         f'<h2>{escape(title)}</h2><p>{escape(description)}</p></div>')


def external(label, url):
    return f'<a href="{escape(url, quote=True)}" target="_blank" rel="noopener noreferrer">{escape(label)} ↗</a>'


def pdf_download(filename, label, key):
    for path in (ROOT / filename, ROOT / "assets" / filename):
        if path.is_file():
            st.download_button(label, path.read_bytes(), file_name=filename,
                               mime="application/pdf", key=key)
            return
    st.caption("The report file is not included in this deployment.")


# ---------------------------- Portfolio content ----------------------------
# Metrics below come from existing project materials or completed data cleaning.
# Update the rental case as the analysis progresses; do not publish client data.
PROJECTS = [
    dict(category="Consumer intelligence / Externship", title="Beats by Dre",
         number="1,300", measure="customer reviews analyzed",
         question="What makes customers trust a premium headphone brand?",
         finding="Solo 4 had an 11.3% low-rating rate versus 1.0% for Studio Pro. Review themes pointed to reliability and comfort as areas to investigate.",
         decision="Recommended addressing trust and product reliability before expanding the premium lineup.",
         tools=["Python", "NLP", "Competitive analysis"],
         links=[("Case study PDF", f"{GITHUB}/Portfolio/blob/main/beats_analysis.pdf"), ("GitHub", f"{GITHUB}/Beats")]),
    dict(category="Behavioral analytics / Personal project", title="Music through the years",
         number="38,977", measure="cleaned Spotify listening records",
         question="How do listening habits change over time, and which preferences persist?",
         finding="ODESZA led the overall listening history with 3,482 plays. Annual artist rankings offered a way to explore changing preferences.",
         decision="Explored how longitudinal behavior can inform questions about personalization, engagement and changing user needs.",
         tools=["Python", "Pandas", "Behavioral analysis"],
         links=[("Case study PDF", f"{GITHUB}/Portfolio/blob/main/spotify_analysis.pdf")]),
    dict(category="Business consulting / In progress", title="Vacation rental growth analytics",
         number="1,488", measure="host reservation records identified",
         question="Where can a local rental business improve revenue, retention and operations?",
         finding="Restructured a raw Airbnb export into analyzable reservation records and separated host bookings from guest reservations.",
         decision="Currently investigating repeat stays, seasonality, cancellations and booking behavior to inform business decisions. No final impact claimed yet.",
         tools=["Python", "Data cleaning", "Business analytics"], links=[]),
    dict(category="Predictive analytics / Training project", title="Customer churn prediction",
         number="0.93", measure="ROC-AUC (CatBoost)",
         question="Which customers are most likely to leave a subscription service?",
         finding="Analyzed more than 7,000 customer records and compared classification models to identify churn risk.",
         decision="Used predictive results to explore how a business could prioritize retention outreach. Actual retention lift was not measured.",
         tools=["Python", "CatBoost", "Classification"],
         links=[("Code & methodology", f"{GITHUB}/customer_churn_prediction")]),
]

OTHER = [
    ("Demand forecasting", "Time-series forecasting of taxi demand to support capacity planning.", f"{GITHUB}/taxi_time_series"),
    ("Age estimation", "Computer vision for image-based age estimation in a retail context.", f"{GITHUB}/computer_vision"),
    ("Profit & risk simulation", "Regression and bootstrapping to compare expected oil-well profit and downside risk.", f"{GITHUB}/well_profit_prediction"),
    ("Video game market analysis", "Exploration of historical game data to support market forecasting.", f"{GITHUB}/video_game_forecasting"),
]

# ---------------------------- UPDATED 4: Visual helpers ----------------------------
def hero_art():
    """Decorative artwork inspired by sound and data; not a measured signal."""
    paths = []
    for i in range(22):
        paths.append(f'<path d="M 4 {48+i*4.4:.1f} C 99 {-20+i*7:.1f}, 173 {214-i*3:.1f}, 316 {46+i*5:.1f}" '
                     f'fill="none" stroke="url(#hero-gradient)" stroke-width="1.25" opacity="{.25+i*.026:.2f}"/>')
    dots = []
    for i in range(15):
        dots.append(f'<circle cx="{15+i*20}" cy="{96+sin(i*.72)*48:.1f}" r="{2.7 if i%4==0 else 1.4}" '
                    f'fill="{["#C7A6F0", "#89C9BA", "#D0EFAB"][i%3]}" opacity=".85"/>')
    return ('<div class="hero-art" aria-hidden="true"><svg viewBox="0 0 320 190" xmlns="http://www.w3.org/2000/svg">'
            '<defs><linearGradient id="hero-gradient" x1="0%" y1="0%" x2="100%" y2="100%">'
            '<stop offset="0%" stop-color="#C7A6F0"/><stop offset="48%" stop-color="#89C9BA"/>'
            '<stop offset="100%" stop-color="#D0EFAB"/></linearGradient></defs>'
            + ''.join(paths+dots) + '</svg></div>')


def case_visual(title):
    """Preview charts use existing reported counts; no synthetic ROC or booking heatmap."""
    bg = "#222B29"
    body = ""
    label = ""
    if title == "Beats by Dre":
        bg = "#292632"
        label = "Low-rating rates: Studio Pro 1.0 percent; Solo 4 11.3 percent."
        for y, name, rate in [(43, "Studio Pro", 1.0), (85, "Solo 4", 11.3)]:
            width = rate/11.3*175
            body += (f'<text x="20" y="{y-6}" fill="#E1D8EA" font-size="12">{name}</text>'
                     f'<rect x="20" y="{y}" width="{width:.1f}" height="12" rx="3" fill="#BFA9DD"/>'
                     f'<text x="{27+width:.1f}" y="{y+11}" fill="#E1D8EA" font-size="12">{rate:.1f}%</text>')
    elif title == "Music through the years":
        label = "Three leading artists by recorded plays: ODESZA 3482, Twenty One Pilots 1657, BRONSON 901."
        for i, (name, count) in enumerate([("ODESZA",3482),("Twenty One Pilots",1657),("BRONSON",901)]):
            y=27+i*31
            body += (f'<text x="20" y="{y}" font-size="10.5" fill="#D7E5DC">{name}</text>'
                     f'<rect x="20" y="{y+5}" width="{count/3482*186:.1f}" height="8" rx="3" fill="{ACCENT if i==0 else "#83B7A5"}"/>'
                     f'<text x="{26+count/3482*186:.1f}" y="{y+13}" font-size="10.5" fill="#D7E5DC">{count:,}</text>')
    elif title == "Vacation rental growth analytics":
        bg = "#22302E"
        label = "1488 host reservation records identified. Data preparation complete; further analysis ongoing."
        body = ('<text x="20" y="28" fill="#DAE8E1" font-size="12">Host reservation records identified</text>'
                '<text x="20" y="77" fill="#C2E2D2" font-size="39" font-weight="700">1,488</text>'
                '<text x="20" y="103" font-size="11" fill="#B8C4BB">Structured data · analysis ongoing</text>')
    else:
        bg="#242C38"
        label="CatBoost ROC-AUC score 0.93. Single metric, not a plotted ROC curve."
        body=('<text x="20" y="29" fill="#D2DCE9" font-size="12">CatBoost · ROC-AUC</text>'
              '<text x="20" y="74" fill="#C1D9F1" font-size="39" font-weight="700">0.93</text>'
              '<rect x="20" y="91" width="240" height="8" rx="4" fill="#405268"/>'
              '<rect x="20" y="91" width="223.2" height="8" rx="4" fill="#9FC7E8"/>')
    return (f'<div class="case-visual"><svg viewBox="0 0 280 120" role="img" aria-label="{escape(label,quote=True)}" xmlns="http://www.w3.org/2000/svg">'
            f'<rect width="280" height="120" fill="{bg}"/>{body}</svg></div>')


def about_photo():
    """Reuse the optional portrait already in the repository, without new assets."""
    for path in (ROOT / "assets" / "about_moi.jpeg", ROOT / "about_moi.jpeg"):
        if path.is_file():
            data = b64encode(path.read_bytes()).decode("ascii")
            return f'<img class="about-photo" src="data:image/jpeg;base64,{data}" alt="Gracie Schmidt" loading="lazy">'
    return ""


# ---------------------------- Homepage ----------------------------
# UPDATED 5: approved introduction; the name is the primary headline.
html(f'<nav class="site-nav" aria-label="Main navigation"><div class="wordmark">PORTFOLIO</div>'
     f'<div class="navlinks"><a href="#work">Work</a><a href="#evidence">Data lab</a><a href="#about">About</a>'
     f'<a href="#contact">Contact</a>{external("GitHub", GITHUB)}</div></nav>')
html(f'<div class="hero"><div><div class="kicker">Data science · growth analytics · human behavior</div>'
     '<h1>Hi, I’m Gracie Schmidt.</h1>'
     '<div class="tagline">Curiosity, creativity &amp; data.</div>'
     '<p>I’m a data scientist, entrepreneur, and creative thinker with 12 years of business ownership experience. '
     'I enjoy understanding people, challenging assumptions, and figuring out how to make things work better.</p>'
     f'<div class="hero-links"><a class="primary" href="#work">Explore my work ↓</a>'
     f'{external("View résumé", RESUME)}</div></div>{hero_art()}</div>')
html('<div class="stats"><div><div class="stat-value">12 years</div><div class="stat-label">Business ownership</div></div>'
     '<div><div class="stat-value">90%</div><div class="stat-label">Repeat-client retention in my wellness business</div></div>'
     '<div><div class="stat-value">1,300</div><div class="stat-label">Consumer reviews analyzed for Beats by Dre</div></div></div>')

section("work", "01 / Selected work", "From questions to decisions.",
        "A selection of my work across customer intelligence, behavioral analytics, business consulting and machine learning.")

# UPDATED 6: compact case previews; click to reveal the evidence and recommendations.
# Spotify is first to emphasize behavioral analytics while preserving all projects.
featured_order = [PROJECTS[1], PROJECTS[0], PROJECTS[2], PROJECTS[3]]
cards = []
for p in featured_order:
    links = ''.join(external(label, url) for label, url in p["links"])
    if p["title"] in ("Beats by Dre", "Music through the years"):
        anchor = "beats-lab" if p["title"] == "Beats by Dre" else "spotify-lab"
        links = f'<a href="#{anchor}">Interactive analysis ↓</a>' + links
    if not links:
        links = '<span style="color:#B8C4BB">Client data private · analysis ongoing</span>'
    cards.append(
        f'<article class="case-card">{case_visual(p["title"])}<div class="case-content">'
        f'<div class="case-meta">{escape(p["category"])}</div>'
        f'<h3>{escape(p["title"])}</h3><div class="case-number">{escape(p["number"])}</div>'
        f'<div class="case-measure">{escape(p["measure"])}</div>'
        f'<p>{escape(p["question"])}</p>{tags(p["tools"])}'
        f'<details class="case-detail"><summary>Explore project</summary>'
        f'<p><strong>Finding.</strong> {escape(p["finding"])}</p>'
        f'<p><strong>Business relevance.</strong> {escape(p["decision"])}</p></details>'
        f'<div class="case-links">{links}</div></div></article>'
    )
html('<div class="case-grid">' + ''.join(cards) + '</div>')

# ---------------------------- Interactive evidence ----------------------------
section("evidence", "02 / Explore the data", "A closer look.",
        "Explore the listening data and consumer review findings. Change the filters or hover over the charts for details.")


def chart_style(fig, height=345):
    fig.update_layout(height=height, paper_bgcolor="#18221D", plot_bgcolor="#18221D",
                      font=dict(color="#D1DAD3", size=13), margin=dict(l=16,r=35,t=30,b=45),
                      showlegend=False, hoverlabel=dict(bgcolor="#26362A", font_color="#F2F5EE"))
    fig.update_xaxes(gridcolor="#34443A", zeroline=False)
    fig.update_yaxes(gridcolor="#34443A", zeroline=False)
    return fig


# Existing summarized project data; this does not load personal raw streaming history.
ARTISTS = {
    "Overall": [("ODESZA",3482),("Twenty One Pilots",1657),("BRONSON",901),("Big Wild",760),("Bob Moses",609),("Crooked Colours",570),("MEMBA",513),("Parry Gripp",510),("PINES",481),("Linkin Park",412)],
    "2023": [("Nine Inch Nails",19),("TOOL",6),("A Perfect Circle",5),("Panic! At The Disco",4),("Deftones",4)],
    "2024": [("Twenty One Pilots",1045),("ODESZA",1038),("BRONSON",332),("Bob Moses",284),("Big Wild",253),("MEMBA",236),("Highly Suspect",228),("pluko",207),("Crooked Colours",204),("Chevelle",195)],
    "2025": [("ODESZA",2072),("Parry Gripp",493),("BRONSON",462),("Big Wild",456),("Twenty One Pilots",400),("PINES",277),("Bob Moses",268),("Crooked Colours",248),("MEMBA",235),("BAYNK",190)],
    "2026": [("ODESZA",372),("Twenty One Pilots",212),("Phantogram",207),("Linkin Park",200),("Ian Asher",155),("RÜFÜS DU SOL",139),("PLÜM",131),("Crooked Colours",118),("LEAP",116),("BRONSON",107)],
}
# UPDATED 7: open Spotify lab by default, with meaningful filters.
html('<div id="spotify-lab" class="kicker">Behavioral analytics / The listening lab</div>')
with st.expander("Spotify — What stays consistent as listening habits change?", expanded=True):
    st.markdown("I used my own listening history to explore the relationship between music, behavior and time. This is an independent project, not work commissioned by Spotify.")
    period_col, count_col = st.columns([2, 1])
    with period_col:
        period = st.selectbox("Listening period", list(ARTISTS), key="listening_period")
    with count_col:
        top_n = st.selectbox("Artists to display", [3, 5, 10], index=1, key="top_artists")
    df = pd.DataFrame(ARTISTS[period], columns=["Artist", "Plays"]).nlargest(top_n, "Plays").sort_values("Plays")
    if len(df) < top_n:
        st.caption(f"Only {len(df)} artists are available in the summary for this period.")
    fig = px.bar(df, x="Plays", y="Artist", orientation="h", text="Plays")
    fig.update_traces(marker_color=[ACCENT if x == df["Plays"].max() else "#78988A" for x in df["Plays"]],
                      texttemplate="%{x:,}", textposition="outside", cliponaxis=False)
    fig.update_xaxes(title="Recorded plays", range=[0, df["Plays"].max()*1.24], tickformat=",")
    fig.update_yaxes(title=None)
    st.plotly_chart(chart_style(fig, 385), use_container_width=True, config={"displayModeBar": False})
    st.caption("Top artists in the available summarized records, not a breakdown of all listening. Annual coverage may differ, so counts should not be interpreted as normalized year-over-year changes.")
    st.markdown("**Product question:** Could a personalization system distinguish enduring tastes from short-term listening patterns? This analysis suggests a question to test, rather than demonstrating a production recommendation model.")
    pdf_download("spotify_analysis.pdf", "Download Spotify analysis (PDF)", "spotify_report")

html('<div id="beats-lab" class="kicker">Consumer intelligence / Product trust</div>')
with st.expander("Beats by Dre — Where does consumer trust break down?", expanded=True):
    st.markdown("A comparison of two Beats models within the review sample. The difference is descriptive, not a causal estimate of product quality.")
    comparison = pd.DataFrame({"Product": ["Studio Pro", "Solo 4"], "Low-rating rate": [1.0, 11.3], "Reviews": [199, 300]})
    fig = px.bar(comparison, x="Low-rating rate", y="Product", orientation="h", text="Low-rating rate",
                 hover_data={"Reviews": True, "Low-rating rate": ":.1f"}, color="Product",
                 color_discrete_sequence=["#8AADA1", ACCENT])
    fig.update_traces(texttemplate="%{x:.1f}%", textposition="outside", cliponaxis=False)
    fig.update_xaxes(title="Low-rating rate (%)", range=[0, 14], ticksuffix="%")
    fig.update_yaxes(title=None, categoryorder="array", categoryarray=["Studio Pro", "Solo 4"])
    st.plotly_chart(chart_style(fig, 270), use_container_width=True, config={"displayModeBar": False})
    st.caption("Product comparison: 499 Beats reviews within the broader 1,300-review study. The 10.3-percentage-point gap is based on rounded rates.")
    st.markdown("**Recommendation:** address recurring reliability and comfort concerns, then validate the next product concept with customers before committing to a launch.")
    pdf_download("beats_analysis.pdf", "Download Beats case study (PDF)", "beats_report")

# ---------------------------- Additional work ----------------------------
section("more-work", "03 / Technical breadth", "More things I’ve explored.",
        "Additional projects in forecasting, computer vision, regression and decision science.")
html('<div class="other-list">' + ''.join(
    f'<div class="other-item"><strong>{escape(title)}</strong><p>{escape(desc)}</p>{external("View repository", url)}</div>'
    for title, desc, url in OTHER) + '</div>'
     f'<p>{external("Browse all GitHub repositories", GITHUB + "?tab=repositories")}</p>')

# ---------------------------- About & contact ----------------------------
html('<div class="about" id="about"><div><div class="kicker">04 / About me</div>'
     '<h2>Business instinct, backed by data.</h2>'
     '<p>I didn’t take a traditional path into data science. Before learning to build predictive models, '
     'I built a business. I spent years understanding customers, managing operations, making marketing decisions '
     'and learning firsthand what it means to be responsible for the outcome.</p>'
     '<p>My background in graphic design and psychology influences how I approach data: I care about why people '
     'make decisions, how information is communicated, and whether an analysis actually helps someone.</p>'
     '<p>Outside work, I’m a mom of four, an outdoor enthusiast and a music lover. I’m usually listening to something, '
     'working on a creative project or finding a new puzzle to solve. I like complicated questions and useful answers.</p></div>'
     '<div class="about-side">' + about_photo() + '<h3>How I work</h3><p>Start with the question. Check the data. Challenge assumptions. '
     'Make the result understandable.</p><h3>Tools & methods</h3>'
     + tags(["Python", "SQL", "Pandas", "Machine learning", "NLP", "Experimentation", "Forecasting", "Tableau", "Plotly", "Streamlit"])
     + '<h3 style="margin-top:22px">Education</h3><p>Data Science — TripleTen, 2026<br>Associate degree — Graphic Design / Psychology</p></div></div>')

html(f'<div class="contact" id="contact"><h2>Let’s connect.</h2><p>I’m interested in data science, product and growth analytics, '
     'and work that connects customer understanding to better business decisions.</p>'
     f'<a href="mailto:{EMAIL}">Email me</a>{external("LinkedIn", LINKEDIN)}{external("GitHub", GITHUB)}{external("Résumé", RESUME)}</div>')
html('<div class="footer">Gracie Schmidt · Leavenworth, Washington · Built with Streamlit and Plotly.</div>')
