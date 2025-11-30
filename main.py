import gradio as gr
import pandas as pd

from src.load_data import load_movielens
from src.content_based import ContentRecommender
from src.tmdb import get_poster_url

# ------------------------------------------------------------
# LOAD DATA
# ------------------------------------------------------------

movies, ratings, tags, links = load_movielens()

movies_full = movies.merge(links, on="movieId", how="left")

with open("templates/card_template.html", "r") as f:
    CARD_TEMPLATE = f.read()

with open("templates/style.css", "r") as f:
    CUSTOM_CSS = f.read()

titles = movies["title"].tolist()
recommender = ContentRecommender(movies, tags)

# ------------------------------------------------------------
# CARD RENDERING
# ------------------------------------------------------------


def format_cards(movie_titles):
    html_output = "<div class='card-container'>"
    for title in movie_titles:
        row = movies_full[movies_full["title"] == title].iloc[0]

        imdb_id = row.get("imdbId")
        tmdb_id = str(row.get("tmdbId")) if pd.notna(
            row.get("tmdbId")) else None
        imdb_url = f"https://www.imdb.com/title/tt{imdb_id}/" if pd.notna(
            imdb_id) else "#"

        poster_url = get_poster_url(tmdb_id) if tmdb_id else None
        if not poster_url:
            poster_url = "https://via.placeholder.com/300x450?text=No+Image"

        card_html = (CARD_TEMPLATE.replace("{{TITLE}}", str(
            row["title"])).replace("{{GENRES}}", str(row["genres"])).replace(
                "{{IMDB_URL}}", imdb_url).replace("{{POSTER_URL}}",
                                                  poster_url))
        html_output += card_html

    html_output += "</div>"
    return html_output


# ------------------------------------------------------------
# PAGINATION LOGIC
# ------------------------------------------------------------

PER_PAGE = 10


def render_page(titles_list, page):
    if not titles_list:
        return "<p style='margin-top:20px;'>No results.</p>", 1, 1

    total_pages = max(1, (len(titles_list) + PER_PAGE - 1) // PER_PAGE)
    page = max(1, min(page, total_pages))

    start = (page - 1) * PER_PAGE
    end = start + PER_PAGE
    page_titles = titles_list[start:end]

    cards_html = format_cards(page_titles)
    cards_html += f"<div class='pagination-row'>Page {page} of {total_pages}</div>"
    return cards_html, page, total_pages


# ------------------------------------------------------------
# EVENT HANDLERS
# ------------------------------------------------------------


def handle_search(query, current_titles, current_page):
    mode = "search"
    query = (query or "").strip()

    if not query:
        return "<p>Type a movie name to get recommendations.</p>", [], 1, 1, mode

    matches = [t for t in titles if query.lower() in t.lower()]
    if not matches:
        return "<p>No movies found.</p>", [], 1, 1, mode

    base_title = matches[0]
    recs = recommender.recommend(base_title, top_n=40)

    html, page, total_pages = render_page(recs, 1)
    return html, recs, page, total_pages, mode


def handle_genre(genre, current_titles, current_page):
    mode = "genre"

    mask = movies_full["genres"].str.contains(genre, na=False)
    subset = movies_full[mask]

    movie_stats = (ratings[ratings["movieId"].isin(
        subset["movieId"])].groupby("movieId")["rating"].agg(["count", "mean"
                                                              ]).reset_index())

    movie_stats = movie_stats[movie_stats["count"] >= 50]
    movie_stats = movie_stats.sort_values(by=["mean", "count"],
                                          ascending=False)

    top_ids = movie_stats["movieId"].tolist()
    top_titles = (subset.set_index("movieId").loc[top_ids]
                  ["title"].drop_duplicates().tolist())

    html, page, total_pages = render_page(top_titles, 1)
    return html, top_titles, page, total_pages, mode


def handle_prev(current_titles, current_page, mode):
    if not current_titles:
        return gr.update(), current_page, mode

    new_page = max(1, current_page - 1)
    html, page, _ = render_page(current_titles, new_page)

    return html, page, mode


def handle_next(current_titles, current_page, mode):
    if not current_titles:
        return gr.update(), current_page, mode

    new_page = current_page + 1
    html, page, _ = render_page(current_titles, new_page)

    return html, page, mode


# ------------------------------------------------------------
# VISIBILITY LOGIC
# ------------------------------------------------------------


def update_visibility(mode, total_pages):
    show_pagination = total_pages > 1

    return {
        search_box: gr.update(visible=(mode == "search")),
        prev_btn: gr.update(visible=show_pagination),
        next_btn: gr.update(visible=show_pagination),
    }


# ------------------------------------------------------------
# UI
# ------------------------------------------------------------

with gr.Blocks() as demo:

    # Load CSS + JS

    gr.HTML(f"<style>{CUSTOM_CSS}</style>")

    with gr.Column(elem_classes="overlay"):
        with gr.Column(elem_classes="center-container"):

            gr.HTML("<div class='app-title'>Movie Recommendation System</div>")

            gr.HTML("""
            <div class="looking-wrapper">
                <span class="looking-prefix">I'm looking for</span>
                <span class="typing-cursor"></span>
            </div>
            """)

            with gr.Row(elem_classes="genre-row"):
                btn_rec = gr.Button("Recommendations",
                                    elem_classes=["genre-btn"])
                btn_action = gr.Button("Action", elem_classes=["genre-btn"])
                btn_fantasy = gr.Button("Fantasy", elem_classes=["genre-btn"])
                btn_horror = gr.Button("Horror", elem_classes=["genre-btn"])
                btn_romance = gr.Button("Romance", elem_classes=["genre-btn"])

            search_box = gr.Textbox(label=None,
                                    placeholder="TYPE TO SEARCH...",
                                    container=False,
                                    elem_classes=["search-box"],
                                    visible=True)

            results_html = gr.HTML()

            state_titles = gr.State([])
            state_page = gr.State(1)
            state_total_pages = gr.State(1)
            state_mode = gr.State("search")

            with gr.Row(elem_classes="pagination-row"):
                prev_btn = gr.Button("Prev",
                                     elem_classes=["pagination-btn"],
                                     visible=False)
                next_btn = gr.Button("Next",
                                     elem_classes=["pagination-btn"],
                                     visible=False)

    # SEARCH
    search_box.submit(
        fn=handle_search,
        inputs=[search_box, state_titles, state_page],
        outputs=[
            results_html, state_titles, state_page, state_total_pages,
            state_mode
        ],
    ).then(
        update_visibility,
        inputs=[state_mode, state_total_pages],
        outputs=[search_box, prev_btn, next_btn],
    )

    # RECOMMENDATIONS BUTTON
    btn_rec.click(
        fn=handle_search,
        inputs=[search_box, state_titles, state_page],
        outputs=[
            results_html, state_titles, state_page, state_total_pages,
            state_mode
        ],
    ).then(
        update_visibility,
        inputs=[state_mode, state_total_pages],
        outputs=[search_box, prev_btn, next_btn],
    )

    # GENRE BUTTONS
    for btn, genre in [(btn_action, "Action"), (btn_fantasy, "Fantasy"),
                       (btn_horror, "Horror"), (btn_romance, "Romance")]:
        btn.click(
            fn=lambda titles, page, g=genre: handle_genre(g, titles, page),
            inputs=[state_titles, state_page],
            outputs=[
                results_html, state_titles, state_page, state_total_pages,
                state_mode
            ],
        ).then(
            update_visibility,
            inputs=[state_mode, state_total_pages],
            outputs=[search_box, prev_btn, next_btn],
        )

    prev_btn.click(handle_prev,
                   inputs=[state_titles, state_page, state_mode],
                   outputs=[results_html, state_page, state_mode])

    next_btn.click(handle_next,
                   inputs=[state_titles, state_page, state_mode],
                   outputs=[results_html, state_page, state_mode])

demo.launch()
