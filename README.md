#🎬 FilmFinds – Movie Recommendation System

A clean, interactive, ML-powered movie recommendation app built with Python, Gradio, and TMDB API, designed to showcase data science + UI skills in a polished portfolio project.

---

##🚀 Overview

FilmFinds is an end-to-end movie recommendation system using the MovieLens dataset and advanced content-based filtering.
The UI is built in Gradio, styled to match modern streaming applications with a minimalist, neon-tinted dark theme.

This project is ideal for:

Data science portfolio building

ML model deployment examples

Showing UI + ML integration skills

Demonstrating API usage (TMDB images)

##✨ Features
🔍 Smart Search

Type any movie name to instantly get ML-driven recommendations.

##🔥 Genre-Based Suggestions

One-click access to curated top movies in:

Action

Fantasy

Horror

Romance

(More genres can easily be added.)

🎞 Poster Fetching via TMDB API

Every recommended movie displays a high-resolution poster fetched live from the TMDB API using its movie/{id}/images endpoint.

🧠 Content-Based Movie Recommender

The model uses:

TF-IDF embeddings from movie tags

Cosine similarity

Multi-feature scoring

---

##🎨 Custom Styled UI

Neon-powered buttons

Smooth hover animations

Clean typography

Modern transparent search bar

Responsive layout

No JavaScript required — stable & fully CSS-driven.

| Part           | Tools Used                               |
| -------------- | ---------------------------------------- |
| **Frontend**   | Gradio (Blocks), Custom CSS              |
| **Backend**    | Python                                   |
| **ML**         | scikit-learn, pandas, numpy              |
| **Dataset**    | MovieLens (movies, ratings, tags, links) |
| **Image API**  | TMDB API (poster loading)                |
| **Deployment** | Replit / Local machine                   |

---

```📁 Project Structure
FilmFinds/
│
├── app.py                # Main Gradio app
│
├── src/
│   ├── load_data.py      # Loads MovieLens data
│   ├── content_based.py  # Recommender model logic
│   ├── tmdb.py           # Poster fetching from TMDB
│
├── templates/
│   ├── card_template.html
│   ├── style.css
│
└── data/
    ├── movies.csv
    ├── ratings.csv
    ├── tags.csv
    ├── links.csv
```
---
##⚙️ How to Run
1. Install dependencies

In your shell:
```pip install -r requirements.txt```
Typical requirements:
```pandas
numpy
scikit-learn
gradio
requests```

2. Add TMDB API Key

You need a TMDB v4 auth token.

Replit:

Add the token to Secrets:

TMDB_API_KEY = "YOUR_API_KEY"

Local:

Create a .env file:

TMDB_API_KEY=YOUR_API_KEY

3. Start the app
python app.py
---
##🤖 Model Details
Content-Based Filtering

The recommender system uses:

TF-IDF vectorization of user tags

Genre-based feature expansion

Cosine similarity calculation

Weighted scoring

No deep learning needed — fast and perfect for portfolio projects.

🖼 TMDB Poster Fetching

We use the new TMDB endpoint:

https://api.themoviedb.org/3/movie/{movie_id}/images


Sent via bearer token

Returns high-quality posters/backdrops

Safely handles missing images

📸 Screenshots

(Add when your UI is fully done — recommended for your GitHub.)

🎯 Why This Project Is Strong for a Portfolio

Shows ML model building

Demonstrates API integration

Uses clean UI/UX design

Has modular code structure

Fully deployable and interactive

Recruiters love UI + ML projects

Looks like a real product, not a notebook demo

🛠 Future Enhancements

Add collaborative filtering

Add hybrid recommenders

User login for personalized profiles

Trending / Popular / Top Rated TMDB data

More genre chips

Infinite scroll

Recommendation explanation engine (“Why this movie?”)

📜 License

MIT License — free to modify and share.