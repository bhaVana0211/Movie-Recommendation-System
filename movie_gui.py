# =====================================
# Netflix-Style Movie Recommender GUI
# =====================================

import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import tkinter as tk


# ==============================
# 1. Load Data
# ==============================
print("Loading data...")

movies = pd.read_csv("movies.csv")
ratings = pd.read_csv("ratings.csv")

ratings = ratings.sample(8000)

# Average ratings
avg_ratings = ratings.groupby('movieId')['rating'].mean().reset_index()
avg_ratings.rename(columns={'rating': 'avg_rating'}, inplace=True)

data = pd.merge(ratings, movies, on='movieId')
data = pd.merge(data, avg_ratings, on='movieId')

movie_matrix = data.pivot_table(index='title', columns='userId', values='rating').fillna(0)

similarity = cosine_similarity(movie_matrix)

similarity_df = pd.DataFrame(similarity, index=movie_matrix.index, columns=movie_matrix.index)

print("Data ready!")


# ==============================
# 2. Recommendation Function
# ==============================
def recommend():
    movie_name = entry.get()

    for widget in result_frame.winfo_children():
        widget.destroy()

    matches = [title for title in similarity_df.index if movie_name.lower() in title.lower()]

    if not matches:
        tk.Label(result_frame, text="❌ Movie not found",
                 bg="#141414", fg="white", font=("Segoe UI", 12)).pack()
        return

    movie_name = matches[0]

    tk.Label(result_frame,
             text=f"Results for: {movie_name}",
             bg="#141414", fg="#E50914",
             font=("Segoe UI", 14, "bold")).pack(pady=10)

    similar_scores = similarity_df[movie_name].sort_values(ascending=False)

    for movie in similar_scores.iloc[1:6].index:
        movie_id = movies[movies['title'] == movie]['movieId'].values[0]
        rating = avg_ratings[avg_ratings['movieId'] == movie_id]['avg_rating'].values
        rating = round(rating[0], 2) if len(rating) > 0 else "N/A"

        # Movie Card
        card = tk.Frame(result_frame, bg="#1f1f1f", padx=10, pady=10)
        card.pack(fill="x", pady=5, padx=10)

        tk.Label(card,
                 text=movie,
                 bg="#1f1f1f",
                 fg="white",
                 font=("Segoe UI", 12, "bold")).pack(anchor="w")

        tk.Label(card,
                 text=f"⭐ Rating: {rating}",
                 bg="#1f1f1f",
                 fg="#b3b3b3",
                 font=("Segoe UI", 10)).pack(anchor="w")


# ==============================
# 3. GUI Layout
# ==============================
root = tk.Tk()
root.title("Movie Recommender")
root.geometry("700x500")
root.configure(bg="#141414")


# Header
header = tk.Label(root,
                  text="MOVIE RECOMMENDER",
                  bg="#141414",
                  fg="#E50914",
                  font=("Segoe UI", 20, "bold"))
header.pack(pady=15)


# Search Bar
search_frame = tk.Frame(root, bg="#141414")
search_frame.pack()

entry = tk.Entry(search_frame,
                 width=40,
                 font=("Segoe UI", 12),
                 bg="#1f1f1f",
                 fg="white",
                 insertbackground="white",
                 relief="flat")
entry.grid(row=0, column=0, padx=10)

btn = tk.Button(search_frame,
                text="Search",
                command=recommend,
                bg="#E50914",
                fg="white",
                font=("Segoe UI", 10, "bold"),
                activebackground="#b20710",
                relief="flat",
                padx=10)
btn.grid(row=0, column=1)


# Scrollable Results
canvas = tk.Canvas(root, bg="#141414", highlightthickness=0)
scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)

result_frame = tk.Frame(canvas, bg="#141414")

result_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=result_frame, anchor="nw")

canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")


root.mainloop()