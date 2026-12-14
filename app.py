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
