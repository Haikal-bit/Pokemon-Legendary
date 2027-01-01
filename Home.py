import streamlit as st

st.set_page_config(
    page_title="Pokémon Legendary Classifier",
    page_icon="⚡",
    layout="wide",
)

ART = (
    "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/"
    "pokemon/other/official-artwork/{}.png"
)

# ---------------------------------------------------------------
# Styling (arena background, hero banner, cards, badges)
# ---------------------------------------------------------------
CSS = """
<style>
.stApp {
  background: linear-gradient(180deg, #cfe3ff 0%, #eef5ff 32%, #e6f5df 100%);
  background-attachment: fixed;
}
.stApp, .stApp p, .stApp li, .stApp span, .stApp label { color: #1f2340; }
.block-container { max-width: 1100px; padding-top: 1.2rem; }

.hero {
  display: flex; align-items: center; justify-content: space-between; gap: 24px; flex-wrap: wrap;
  padding: 30px 36px; border-radius: 22px; margin-bottom: 8px;
  background: linear-gradient(120deg, #11143a 0%, #252a6b 70%, #3a3f9a 100%);
  border-bottom: 8px solid #ee1515;
  box-shadow: 0 10px 30px rgba(17,20,58,.35);
}
.stApp .hero h1, .stApp .hero h1 * { color: #ffffff !important; margin: 0; font-size: 2.5rem; font-weight: 800; line-height: 1.15; padding: 0; }
.stApp .hero p { color: #d8defc !important; margin: 8px 0 12px 0; font-size: 1.05rem; }
.chip {
  display: inline-block; padding: 4px 14px; margin: 4px 8px 0 0; border-radius: 999px;
  background: rgba(255,255,255,.14); border: 1px solid rgba(255,255,255,.35);
  color: #ffffff !important; font-size: .85rem; font-weight: 600;
}
.ball {
  width: 150px; height: 150px; border-radius: 50%; position: relative; flex-shrink: 0;
  background: linear-gradient(180deg, #ee1515 0 46%, #222 46% 54%, #ffffff 54% 100%);
  border: 6px solid #222; box-shadow: 0 10px 26px rgba(0,0,0,.45);
}
.ball::after {
  content: ""; position: absolute; top: 50%; left: 50%; width: 44px; height: 44px; margin: -22px 0 0 -22px;
  border-radius: 50%; background: #ffffff; border: 6px solid #222; box-shadow: inset 0 0 0 4px #e3e3e3;
}

.badges { display: flex; gap: 18px; flex-wrap: wrap; justify-content: center; margin: 22px 0 6px 0; }
.badgebox { text-align: center; font-size: .72rem; font-weight: 700; color: #3b4070; letter-spacing: .5px; }
.badge {
  width: 62px; height: 62px; border-radius: 50%; margin: 0 auto 4px auto;
  display: flex; align-items: center; justify-content: center; font-size: 1.65rem;
  border: 4px solid #ffffff; box-shadow: 0 0 0 3px rgba(20,23,61,.35), 0 6px 14px rgba(20,23,61,.30);
}

.sec {
  display: flex; align-items: center; gap: 10px; margin: 30px 0 10px 0;
  font-size: 1.55rem; font-weight: 800; color: #14173d;
}
.mini {
  width: 22px; height: 22px; border-radius: 50%; display: inline-block; flex-shrink: 0;
  background: linear-gradient(180deg, #ee1515 0 46%, #222 46% 54%, #ffffff 54% 100%); border: 2px solid #222;
}
.card {
  background: #ffffff; border-radius: 16px; padding: 18px 24px; margin: 10px 0;
  border-top: 5px solid #ee1515; box-shadow: 0 4px 18px rgba(20,23,61,.12);
}
.card p, .card li { color: #1f2340; line-height: 1.55; }

.grid5 { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 14px; margin: 10px 0; }
.mon {
  background: #ffffff; border-radius: 16px; padding: 12px 10px 14px 10px; text-align: center;
  box-shadow: 0 4px 18px rgba(20,23,61,.12);
}
.mon img { width: 100%; max-width: 140px; height: auto; }
.mon .nm { font-weight: 800; color: #14173d; margin-top: 4px; }
.mon .tt { font-size: .8rem; color: #4a5080; margin: 2px 0 6px 0; }
.tag { display: inline-block; padding: 2px 12px; border-radius: 999px; font-size: .75rem; font-weight: 700; }
.tag-l { background: #ffd54a; color: #5a4300 !important; }
.tag-n { background: #e0e4ee; color: #333a5c !important; }
.grid4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; margin: 10px 0; }
@media (max-width: 800px) { .grid4 { grid-template-columns: repeat(2, 1fr); } }
.tag-q { background: #e9ecff; color: #3b4070 !important; }

.stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 14px; margin: 10px 0; }
.stat {
  background: #14173d; border-radius: 16px; padding: 16px 12px; text-align: center;
  border-bottom: 5px solid #ffd54a; box-shadow: 0 4px 18px rgba(20,23,61,.25);
}
.stat .big { color: #ffd54a !important; font-size: 1.9rem; font-weight: 800; line-height: 1.1; }
.stat .lab { color: #cfd5ff !important; font-size: .85rem; margin-top: 4px; }

.steps { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 14px; margin: 10px 0; }
.step { background: #ffffff; border-radius: 16px; padding: 14px 18px; box-shadow: 0 4px 18px rgba(20,23,61,.12); }
.step .n {
  display: inline-flex; width: 30px; height: 30px; border-radius: 50%; align-items: center; justify-content: center;
  background: #ee1515; color: #ffffff !important; font-weight: 800; margin-right: 8px;
}
.step p { color: #1f2340; margin: 6px 0 0 0; }

.rai {
  background: #fff8e6; border-radius: 16px; padding: 18px 24px; margin: 10px 0;
  border-left: 8px solid #f59f00; box-shadow: 0 4px 18px rgba(20,23,61,.12);
}
.rai .lead { font-weight: 800; color: #7a4a00; margin: 0 0 8px 0; }
.rai li, .rai p { color: #3d2f10; line-height: 1.55; }

.foot { text-align: center; color: #4a5080; font-size: .85rem; margin: 30px 0 6px 0; }
.foot a { color: #252a6b; }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# ---------------------------------------------------------------
# Hero banner
# ---------------------------------------------------------------
st.markdown(
    """
<div class="hero">
<div>
<h1>Pokémon Legendary Classifier</h1>
<p>Can a machine tell a Legendary Pokémon from an ordinary one, using only its stats and types?</p>
<span class="chip">3 models</span><span class="chip">800 Pokémon</span><span class="chip">Generations 1 to 6</span><span class="chip">BICS 2303 · Group Kuda</span>
</div>
<div class="ball"></div>
</div>
""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------
# Decorative type badges
# ---------------------------------------------------------------
BADGES = [
    ("Fire", "🔥", "#f08030"), ("Water", "💧", "#6890f0"), ("Grass", "🌿", "#78c850"),
    ("Electric", "⚡", "#f8d030"), ("Psychic", "🔮", "#f85888"), ("Ice", "❄️", "#98d8d8"),
    ("Dragon", "🐉", "#7038f8"), ("Ghost", "👻", "#705898"),
]
badge_html = "".join(
    f'<div class="badgebox"><div class="badge" style="background:{c}">{e}</div>{n.upper()}</div>'
    for n, e, c in BADGES
)
st.markdown(f'<div class="badges">{badge_html}</div>', unsafe_allow_html=True)

# ---------------------------------------------------------------
# About
# ---------------------------------------------------------------
st.markdown('<div class="sec"><span class="mini"></span>About this project</div>', unsafe_allow_html=True)
st.markdown(
    """
<div class="card">
<p>This app predicts whether a Pokémon is <b>Legendary</b> or <b>Non-Legendary</b> from its battle stats, types and generation. It is the user interface for our previous assignment, where we compared three supervised learning algorithms: <b>Logistic Regression</b>, <b>Decision Tree</b> and <b>K-Nearest Neighbours (KNN)</b>.</p>
<p>You can type in the details of one Pokémon, choose one of the three algorithms, and see whether the model predicts Legendary or Non-Legendary.</p>
</div>
""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------
# Dataset section
# ---------------------------------------------------------------
st.markdown('<div class="sec"><span class="mini"></span>The dataset</div>', unsafe_allow_html=True)
st.markdown(
    """
<div class="stats">
<div class="stat"><div class="big">800</div><div class="lab">Rows</div></div>
<div class="stat"><div class="big">65</div><div class="lab">Legendary (8.1%)</div></div>
<div class="stat"><div class="big">735</div><div class="lab">Non-Legendary (91.9%)</div></div>
<div class="stat"><div class="big">1 to 6</div><div class="lab">Generations</div></div>
</div>
<div class="card">
<p>We use the <i>Pokemon with Stats</i> dataset from Kaggle (Barradas, 2016), which is free to use under the CC0 licence. The 800 rows cover 721 Pokémon species plus alternate forms such as Mega Evolutions. The models use the six battle stats (HP, Attack, Defense, Sp. Atk, Sp. Def, Speed), the total of those stats, the generation, the two types, and whether the Pokémon is a Mega form.</p>
<p>Dataset link: <a href="https://www.kaggle.com/datasets/abcsds/pokemon" target="_blank">https://www.kaggle.com/datasets/abcsds/pokemon</a></p>
</div>
""",
    unsafe_allow_html=True,
)

st.markdown('<div class="sec"><span class="mini"></span>Can you tell them apart?</div>', unsafe_allow_html=True)
st.write(
    "Here are eight Pokémon, all with a stat total between 600 and 700. Four are Legendary and four are not. "
    "Can you tell which is which?"
)
reveal = st.toggle("Reveal the answers", value=False)

# (Pokédex / form id for the picture, name, types, total, is Legendary in the dataset)
SHOW = [
    (289, "Slaking", "Normal", 670, False),
    (643, "Reshiram", "Dragon / Fire", 680, True),
    (10036, "Mega Blastoise", "Water", 630, False),
    (486, "Regigigas", "Normal", 670, True),
    (383, "Groudon", "Ground", 670, True),
    (10034, "Mega Charizard X", "Fire / Dragon", 634, False),
    (382, "Kyogre", "Water", 670, True),
    (10064, "Mega Swampert", "Water / Ground", 635, False),
]


def tag(leg):
    if not reveal:
        return '<span class="tag tag-q">Legendary?</span>'
    if leg:
        return '<span class="tag tag-l">Legendary</span>'
    return '<span class="tag tag-n">Non-Legendary</span>'


cards = "".join(
    f'<div class="mon"><img src="{ART.format(i)}" alt="{n}">'
    f'<div class="nm">{n}</div><div class="tt">{t} · Total {tot}</div>{tag(leg)}</div>'
    for i, n, t, tot, leg in SHOW
)
st.markdown(f'<div class="grid4">{cards}</div>', unsafe_allow_html=True)
st.caption(
    "The totals only range from 630 to 680, and several pairs share a type: Slaking and Regigigas are both Normal "
    "with 670, and Mega Charizard X and Reshiram are both Fire and Dragon. Stats alone do not separate them easily, "
    "which is why the models look at many features together. In the dataset, Mega forms have their own rows and "
    "are labelled Non-Legendary."
)

# ---------------------------------------------------------------
# User guide
# ---------------------------------------------------------------
st.markdown('<div class="sec"><span class="mini"></span>How to use the app</div>', unsafe_allow_html=True)
st.markdown(
    """
<div class="steps">
<div class="step"><span class="n">1</span><b>Open Predict</b><p>Choose the Predict page from the sidebar.</p></div>
<div class="step"><span class="n">2</span><b>Give the input</b><p>Fill in the types, the six battle stats and the generation of one Pokémon, and tick Mega Evolution if it applies.</p></div>
<div class="step"><span class="n">3</span><b>Choose an algorithm</b><p>Pick Logistic Regression, Decision Tree or K-Nearest Neighbours, then click Predict.</p></div>
<div class="step"><span class="n">4</span><b>Read the result</b><p>The app shows Legendary or Not Legendary, together with the probability that the Pokémon is Legendary.</p></div>
<div class="step"><span class="n">5</span><b>Fix any errors</b><p>If a value is missing or out of range, a message explains what to fix. Nothing is predicted until the input is valid.</p></div>
<div class="step"><span class="n">6</span><b>Check the models</b><p>Open the Model Performance page to see accuracy, precision, recall, F1-score and the confusion matrix of each model.</p></div>
</div>
""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------
# Responsible AI notice
# ---------------------------------------------------------------
st.markdown('<div class="sec"><span class="mini"></span>Responsible AI notice</div>', unsafe_allow_html=True)
st.markdown(
    """
<div class="rai">
<p class="lead">Please read before using the predictions. This is a student project and its results are not guaranteed to be correct.</p>
<ul>
<li><b>The labels are not perfect.</b> In the dataset, Mew and Celebi are marked Non-Legendary while Jirachi is marked Legendary, even though all three are Mythical Pokémon. We kept the original labels, so the models learn from this inconsistency.</li>
<li><b>Limited data.</b> The dataset only covers Generations 1 to 6. Newer Pokémon are not included, so predictions for them may be unreliable.</li>
<li><b>Small test set.</b> Only 13 Legendary Pokémon were in our test set, so one extra correct or wrong prediction changes the scores a lot. The reported performance is only a rough guide.</li>
<li><b>Imbalanced classes.</b> Only 8.1% of the Pokémon are Legendary. Because of this, a model can look accurate while missing Legendary Pokémon, which is why we also look at precision, recall and F1-score.</li>
<li><b>Models can disagree.</b> The three models learn in different ways and can give different answers for the same Pokémon. Treat a prediction as a suggestion, not a fact.</li>
<li><b>Privacy.</b> The app does not store the values you enter or the files you upload. They are only used to make the prediction during your session.</li>
</ul>
</div>
""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------
# Footer / credits
# ---------------------------------------------------------------
st.markdown(
    """
<div class="foot">
Group Kuda · BICS 2303 Intelligent Systems · Semester 1 2026/2027<br>
Pokémon and its artwork belong to Nintendo, Game Freak and The Pokémon Company, and are shown here for educational purposes only.
Images come from the <a href="https://github.com/PokeAPI/sprites" target="_blank">PokeAPI sprites</a> repository and need an internet connection to load.
</div>
""",
    unsafe_allow_html=True,
)
