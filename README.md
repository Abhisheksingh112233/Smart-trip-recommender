# AI Destination: travel recommender

A content-based recommendation system for Indian travel destinations.

**Stack:** Python, pandas, scikit-learn (TF-IDF, cosine similarity), Streamlit

## Run
    pip install -r requirements.txt
    streamlit run app.py

## How it works
1. Each destination's tags become a TF-IDF vector.
2. Your text becomes a vector in the same space.
3. Cosine similarity ranks destinations; budget and month filter them.

## Deploy free
Push these files to a public GitHub repository, sign in at share.streamlit.io,
create an app from the repository and choose `app.py`.

## Limitations
- Small hand-made dataset; costs and seasons are illustrative estimates.
- Matches words only: "seaside" will not find "beach".

## Next steps
Sentence embeddings for synonyms, user ratings, an evaluation set (Precision@5).
