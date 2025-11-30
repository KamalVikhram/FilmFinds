import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class ContentRecommender:
    def __init__(self, movies, tags):
        self.movies = movies.copy()
        self.tags = tags.copy()

        # Aggregate tags per movie
        tag_data = tags.groupby("movieId")["tag"].apply(lambda x: " ".join(x)).reset_index()
        self.movies = pd.merge(self.movies, tag_data, on="movieId", how="left")

        # Combine genres + tags
        self.movies["combined"] = (
            self.movies["genres"].fillna("") + " " +
            self.movies["tag"].fillna("")
        )

        # TF-IDF vectorization
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.tfidf_matrix = self.vectorizer.fit_transform(self.movies["combined"])

        # Precompute cosine similarity
        self.sim_matrix = cosine_similarity(self.tfidf_matrix)

    def recommend(self, movie_title, top_n=10):
        if movie_title not in self.movies["title"].values:
            return ["Movie not found"]

        idx = self.movies[self.movies["title"] == movie_title].index[0]
        scores = list(enumerate(self.sim_matrix[idx]))
        scores = sorted(scores, key=lambda x: x[1], reverse=True)
        top_scores = scores[1: top_n + 1]

        recommended_ids = [i[0] for i in top_scores]
        return self.movies.iloc[recommended_ids]["title"].tolist()
