import calendar
import streamlit as st
from recommender import recommend

st.set_page_config(page_title="AI Destination", page_icon="🧭")
st.title("AI Destination")
st.write("Describe your trip and get places in India that match.")

query = st.text_input("What do you enjoy?", "peaceful mountains and nature")
budget = st.slider("Budget per person per day (₹)", 1000, 6000, 3000, 100)
month = st.selectbox("Travel month", range(1, 13), index=0,
                     format_func=lambda m: calendar.month_name[m])
days = st.number_input("Number of days", 1, 30, 3)

results = recommend(query, budget, month)
if results.empty:
    st.info("No match. Try words like beach, history or wildlife, raise the budget, or change the month.")
for _, r in results.iterrows():
    st.subheader(f"{r['name']}, {r['state']}")
    st.progress(float(r["score"]), text=f"Similarity {r['score']:.0%}")
    st.write(f"Tags: {r['tags']}")
    st.write(f"Rough cost for {days} days: ₹{r['cost_per_day'] * days:,} (excluding travel to the place)")
st.caption("Costs and seasons are sample estimates. Check current prices before booking.")
