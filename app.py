"""Gracie Schmidt | Portfolio. Replace the existing app.py with this file."""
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
