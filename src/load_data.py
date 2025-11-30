import pandas as pd


def load_movielens(path="data/"):
    movies = pd.read_csv(path + "movies.csv")
    ratings = pd.read_csv(path + "ratings.csv")
    tags = pd.read_csv(path + "tags.csv")

    # Important: load links with correct dtypes
    links = pd.read_csv(path + "links.csv",
                        dtype={
                            "movieId": int,
                            "imdbId": str,
                            "tmdbId": str
                        })

    # Make sure movieId is int everywhere
    movies["movieId"] = movies["movieId"].astype(int)
    ratings["movieId"] = ratings["movieId"].astype(int)
    tags["movieId"] = tags["movieId"].astype(int)

    return movies, ratings, tags, links
