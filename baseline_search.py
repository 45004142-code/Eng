import sys

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from load_corpus import documents, ds

if len(sys.argv) < 2:
    print('Usage: python baseline_search.py "your query"')
    sys.exit(1)

query = " ".join(sys.argv[1:])

print(f'\nQuery: "{query}"')

# Fit the TF-IDF vectorizer on the corpus
vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(documents)

# Vectorize the query using the same vectorizer
query_vector = vectorizer.transform([query])

# Calculate cosine similarity
similarities = cosine_similarity(query_vector, tfidf_matrix).flatten()

# Rank documents by similarity score
ranked_indices = similarities.argsort()[::-1]

ranked_indices = [
    i for i in ranked_indices
    if similarities[i] > 0
]

# Display the top 10 results
for rank, index in enumerate(ranked_indices[:10], start=1):
    score = similarities[index]

    movie = ds[int(index)]
    title = movie.get("Title", "Unknown title")
    plot = documents[index]

    print(f"\n{rank}. (score {score:.3f}) {title}")
    print(plot[:300] + "..." if len(plot) > 300 else plot)