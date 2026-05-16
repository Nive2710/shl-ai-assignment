import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load catalog
df = pd.read_csv("catalog.csv")

texts = df["name"].astype(str).tolist()

# TF-IDF vectorizer
vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform(texts)


def recommend(query, top_k=5):

    query_vector = vectorizer.transform([query])

    similarities = cosine_similarity(
        query_vector,
        tfidf_matrix
    ).flatten()

    top_indices = similarities.argsort()[-top_k:][::-1]

    results = []

    for idx in top_indices:

        results.append({
            "name": df.iloc[idx]["name"],
            "url": df.iloc[idx]["url"],
            "test_type": "Assessment"
        })

    return results