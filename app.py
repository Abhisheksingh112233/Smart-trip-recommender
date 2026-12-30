import calendar
import streamlit as st
from recommender import recommend

st.set_page_config(page_title="AI Destination", page_icon="🧭", layout="wide")

st.markdown("""
<div style="background:linear-gradient(120deg,#0f766e,#1d4ed8);padding:2rem;
border-radius:18px;color:white;margin-bottom:1.5rem">
<div style="font-size:2.4rem;font-weight:800">🧭 AI Destination</div>
<div style="font-size:1.1rem">Tell us what you love. Find your next trip in India.</div>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("Plan your trip")
    budget = st.slider("Budget per person per day (₹)", 1000, 6000, 3000, 100)
    month = st.selectbox("Travel month", range(1, 13),
                         format_func=lambda m: calendar.month_name[m])
    days = st.number_input("Number of days", 1, 30, 3)

query = st.text_input("What do you enjoy?", "peaceful mountains and nature")

ICONS = {"beach": "🏖️", "mountains": "🏔️", "wildlife": "🐅", "desert": "🏜️",
         "spiritual": "🛕", "history": "🏛️", "backwater": "🛶", "hills": "⛰️"}

results = recommend(query, budget, month)

if results.empty:
    st.info("No match. Try beach, history or wildlife, raise the budget, or change the month.")
else:
    st.subheader("Top picks for you")
    columns = st.columns(2)
    for i, (_, r) in enumerate(results.iterrows()):
        tags = r["tags"].split()
        icon = next((ICONS[t] for t in tags if t in ICONS), "📍")
        with columns[i % 2].container(border=True):
            st.markdown(f"### {icon} {r['name']}")
            st.caption(r["state"])
            st.markdown(" ".join(f"`{t}`" for t in tags))
            st.metric(f"Estimated cost, {days} days", f"₹{r['cost_per_day'] * days:,}")
            st.progress(float(r["score"]), text=f"Similarity {r['score']:.0%}")

st.caption("Costs and seasons are sample estimates and exclude travel to the place.")
