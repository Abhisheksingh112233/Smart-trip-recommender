"""Content-based recommender: TF-IDF vectors + cosine similarity."""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv("destinations.csv")
vectorizer = TfidfVectorizer()
matrix = vectorizer.fit_transform(df["tags"])


def recommend(query, budget, month, top_n=5):
    """Return the best matches within the daily budget and travel month."""
    result = df.copy()
    result["score"] = cosine_similarity(vectorizer.transform([query]), matrix)[0]
    in_season = result["best_months"].apply(lambda m: str(month) in str(m).split())
    result = result[in_season & (result["cost_per_day"] <= budget) & (result["score"] > 0)]
    return result.sort_values("score", ascending=False).head(top_n)
