from pathlib import Path
from html import escape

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
.block-container {max-width:1120px;padding:2rem 2rem 3.5rem;}
.stApp h1,.stApp h2,.stApp h3,.stApp h4 {color:#F2F5EE;letter-spacing:-.035em;}
[data-testid="stMarkdownContainer"] p,[data-testid="stMarkdownContainer"] li {color:#D1DAD3;}
[data-testid="stCaptionContainer"] p {color:#A8B3B0;}
.stApp a {color:#C5E8AB;text-decoration:none;}
.stApp a:hover {text-decoration:underline;}
.site-nav {display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;
 padding:0 0 20px;border-bottom:1px solid #34403A;}
.wordmark {font-size:1rem;letter-spacing:.06em;font-weight:800;color:#F2F5EE;}
.navlinks {display:flex;gap:20px;flex-wrap:wrap;font-size:.9rem;}
.navlinks a {color:#D1DAD3;}
.hero {padding:64px 0 42px;position:relative;}
.kicker {color:#C5E8AB;font-size:.75rem;letter-spacing:.14em;font-weight:700;text-transform:uppercase;}
.hero h1 {font-size:clamp(2.8rem,6.8vw,5.9rem);line-height:1.01;margin:16px 0 22px;
 letter-spacing:-.062em;max-width:940px;font-weight:780;}
.hero h1 span {color:#C5E8AB;}
.hero p {font-size:clamp(1.02rem,1.8vw,1.22rem);line-height:1.65;max-width:730px;color:#C2CDC5;margin:0 0 24px;}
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
.case-card {display:flex;flex-direction:column;min-width:0;background:#18221D;border:1px solid #34443A;
 border-radius:12px;padding:24px;transition:border-color .18s ease;}
.case-card:hover {border-color:#76916F;}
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
 .block-container {padding:1.25rem 1rem 2rem;}
 .hero {padding:38px 0 30px;}
 .case-grid,.other-list,.about {grid-template-columns:1fr;}
 .case-card {padding:20px;}
 .stats {gap:10px;}
 .navlinks {gap:12px;}
 .about {gap:12px;}
}
@media(prefers-reduced-motion:reduce) {* {transition:none!important;}}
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

# ---------------------------- Homepage ----------------------------
html(f'<nav class="site-nav" aria-label="Main navigation"><div class="wordmark">GRACIE SCHMIDT</div>'
     f'<div class="navlinks"><a href="#work">Work</a><a href="#about">About</a>'
     f'<a href="#contact">Contact</a>{external("GitHub", GITHUB)}</div></nav>')
html(f'<div class="hero"><div class="kicker">Data science · growth analytics · human behavior</div>'
     '<h1>I use data to understand people.<br><span>And make better decisions.</span></h1>'
     '<p>Hi, I’m Gracie. I spent 12 years building a wellness business before moving into data science. '
     'Now I bring business experience, curiosity and technical skills together to investigate what drives customer behavior, '
     'find growth opportunities and make complex problems easier to understand.</p>'
     f'<div class="hero-links"><a class="primary" href="#work">Explore my work ↓</a>'
     f'{external("View résumé", RESUME)}{external("LinkedIn", LINKEDIN)}</div></div>')
html('<div class="stats"><div><div class="stat-value">12 years</div><div class="stat-label">Business ownership</div></div>'
     '<div><div class="stat-value">90%</div><div class="stat-label">Repeat-client retention in my wellness business</div></div>'
     '<div><div class="stat-value">1,300</div><div class="stat-label">Consumer reviews analyzed for Beats by Dre</div></div></div>')

section("work", "01 / Selected work", "From questions to decisions.",
        "A selection of my work across customer intelligence, behavioral analytics, business consulting and machine learning.")

cards = []
for p in PROJECTS:
    links = ''.join(external(label, url) for label, url in p["links"])
    if not links:
        links = '<span style="color:#B8C4BB">Client data private · analysis ongoing</span>'
    cards.append(
        f'<article class="case-card"><div class="case-meta">{escape(p["category"])}</div>'
        f'<h3>{escape(p["title"])}</h3><div class="case-number">{escape(p["number"])}</div>'
        f'<div class="case-measure">{escape(p["measure"])}</div>'
        f'<p><strong>Question.</strong> {escape(p["question"])}</p>'
        f'<p><strong>Finding.</strong> {escape(p["finding"])}</p>'
        f'<p><strong>Business relevance.</strong> {escape(p["decision"])}</p>'
        f'{tags(p["tools"])}<div class="case-links">{links}</div></article>'
    )
html('<div class="case-grid">' + ''.join(cards) + '</div>')

# ---------------------------- Interactive evidence ----------------------------
section("evidence", "02 / Explore the data", "A closer look.",
        "Two interactive examples of how I turn data into a story. Open a case to explore the findings.")


def chart_style(fig, height=345):
    fig.update_layout(height=height, paper_bgcolor="#18221D", plot_bgcolor="#18221D",
                      font=dict(color="#D1DAD3", size=13), margin=dict(l=16,r=35,t=30,b=45),
                      showlegend=False, hoverlabel=dict(bgcolor="#26362A", font_color="#F2F5EE"))
    fig.update_xaxes(gridcolor="#34443A", zeroline=False)
    fig.update_yaxes(gridcolor="#34443A", zeroline=False)
    return fig


with st.expander("Beats by Dre — Where does consumer trust break down?", expanded=False):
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

# Existing summarized project data; this does not load personal raw streaming history.
ARTISTS = {
    "Overall": [("ODESZA",3482),("Twenty One Pilots",1657),("BRONSON",901),("Big Wild",760),("Bob Moses",609),("Crooked Colours",570),("MEMBA",513),("Parry Gripp",510),("PINES",481),("Linkin Park",412)],
    "2023": [("Nine Inch Nails",19),("TOOL",6),("A Perfect Circle",5),("Panic! At The Disco",4),("Deftones",4)],
    "2024": [("Twenty One Pilots",1045),("ODESZA",1038),("BRONSON",332),("Bob Moses",284),("Big Wild",253),("MEMBA",236),("Highly Suspect",228),("pluko",207),("Crooked Colours",204),("Chevelle",195)],
    "2025": [("ODESZA",2072),("Parry Gripp",493),("BRONSON",462),("Big Wild",456),("Twenty One Pilots",400),("PINES",277),("Bob Moses",268),("Crooked Colours",248),("MEMBA",235),("BAYNK",190)],
    "2026": [("ODESZA",372),("Twenty One Pilots",212),("Phantogram",207),("Linkin Park",200),("Ian Asher",155),("RÜFÜS DU SOL",139),("PLÜM",131),("Crooked Colours",118),("LEAP",116),("BRONSON",107)],
}
with st.expander("Spotify — What stays consistent as listening habits change?", expanded=False):
    st.markdown("I used my own listening history to explore the relationship between music, behavior and time. This is an independent project, not work commissioned by Spotify.")
    period = st.selectbox("Listening period", list(ARTISTS), key="listening_period")
    df = pd.DataFrame(ARTISTS[period], columns=["Artist", "Plays"]).sort_values("Plays")
    fig = px.bar(df, x="Plays", y="Artist", orientation="h", text="Plays")
    fig.update_traces(marker_color=[ACCENT if x == df["Plays"].max() else "#78988A" for x in df["Plays"]],
                      texttemplate="%{x:,}", textposition="outside", cliponaxis=False)
    fig.update_xaxes(title="Recorded plays", range=[0, df["Plays"].max()*1.24], tickformat=",")
    fig.update_yaxes(title=None)
    st.plotly_chart(chart_style(fig, 385), use_container_width=True, config={"displayModeBar": False})
    st.caption("Top artists in the available summarized records, not a breakdown of all listening. Annual coverage may differ, so counts should not be interpreted as normalized year-over-year changes.")
    st.markdown("**Product question:** Could a personalization system distinguish enduring tastes from short-term listening patterns? This analysis suggests a question to test, rather than demonstrating a production recommendation model.")
    pdf_download("spotify_analysis.pdf", "Download Spotify analysis (PDF)", "spotify_report")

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
     '<div class="about-side"><h3>How I work</h3><p>Start with the question. Check the data. Challenge assumptions. '
     'Make the result understandable.</p><h3>Tools & methods</h3>'
     + tags(["Python", "SQL", "Pandas", "Machine learning", "NLP", "Experimentation", "Forecasting", "Tableau", "Plotly", "Streamlit"])
     + '<h3 style="margin-top:22px">Education</h3><p>Data Science — TripleTen, 2026<br>Associate degree — Graphic Design / Psychology</p></div></div>')

html(f'<div class="contact" id="contact"><h2>Let’s connect.</h2><p>I’m interested in data science, product and growth analytics, '
     'and work that connects customer understanding to better business decisions.</p>'
     f'<a href="mailto:{EMAIL}">Email me</a>{external("LinkedIn", LINKEDIN)}{external("GitHub", GITHUB)}{external("Résumé", RESUME)}</div>')
html('<div class="footer">Gracie Schmidt · Leavenworth, Washington · Built with Streamlit and Plotly.</div>')
