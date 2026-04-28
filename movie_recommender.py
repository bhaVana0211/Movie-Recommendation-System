# =====================================
# Fast Movie Recommendation System
# =====================================

import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity


# ==============================
# 1. Load Data
# ==============================
print("Loading datasets...")

movies = pd.read_csv("movies.csv")
ratings = pd.read_csv("ratings.csv")


# ==============================
# 2. Reduce Dataset (IMPORTANT)
# ==============================
print("Reducing dataset size...")

# Take only top 10000 ratings (FAST)
ratings = ratings.head(10000)

# Merge
data = pd.merge(ratings, movies, on='movieId')


# ==============================
# 3. Create Matrix
# ==============================
movie_matrix = data.pivot_table(index='title', columns='userId', values='rating')

movie_matrix = movie_matrix.fillna(0)

print("Matrix shape:", movie_matrix.shape)


# ==============================
# 4. Similarity
# ==============================
similarity = cosine_similarity(movie_matrix)

similarity_df = pd.DataFrame(
    similarity,
    index=movie_matrix.index,
    columns=movie_matrix.index
)


# ==============================
# 5. Recommendation Function
# ==============================
def recommend(movie_name):
    if movie_name not in similarity_df.columns:
        print("❌ Movie not found!")
        return

    print(f"\n🎬 Recommendations for '{movie_name}':\n")

    similar_scores = similarity_df[movie_name].sort_values(ascending=False)

    for movie in similar_scores.iloc[1:6].index:
        print(movie)


# ==============================
# 6. Run
# ==============================
movie = input("\nEnter a movie name: ")
recommend(movie)