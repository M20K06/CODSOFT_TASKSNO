"""
TASK 4: Simple Recommendation System (Content-Based Filtering)
CodSoft AI Internship

Movies ko unke genres ke basis pe recommend karta hai using
cosine similarity. Koi extra library ki zaroorat nahi (sklearn use kiya hai).

Install this first:
    pip install pandas scikit-learn
"""

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Sample dataset (aap ise apni pasand ke hisaab se badal sakte ho)
data = {
    "title": [
        "The Matrix", "John Wick", "The Notebook",
        "Inception", "Titanic", "Interstellar",
        "La La Land", "The Dark Knight"
    ],
    "genres": [
        "Action Sci-Fi", "Action Thriller", "Romance Drama",
        "Action Sci-Fi Thriller", "Romance Drama", "Sci-Fi Adventure Drama",
        "Romance Musical Drama", "Action Crime Thriller"
    ]
}

df = pd.DataFrame(data)

# Genres ko numeric vectors me convert karte hai
vectorizer = CountVectorizer()
genre_matrix = vectorizer.fit_transform(df["genres"])

# Similarity matrix banate hai (har movie ki har movie se similarity)
similarity_matrix = cosine_similarity(genre_matrix)


def recommend(movie_title, num_recommendations=3):
    if movie_title not in df["title"].values:
        return f"'{movie_title}' not found in dataset."

    idx = df[df["title"] == movie_title].index[0]
    similarity_scores = list(enumerate(similarity_matrix[idx]))
    similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)

    recommendations = []
    for i, score in similarity_scores[1:num_recommendations + 1]:
        recommendations.append(df["title"][i])

    return recommendations


def main():
    print("Available movies:", list(df["title"]))
    movie = input("Enter a movie you like: ")
    recs = recommend(movie)
    print(f"Because you liked '{movie}', you might also enjoy:", recs)


if __name__ == "__main__":
    main()
