
import streamlit as st
import pandas as pd
import joblib

from sklearn.metrics.pairwise import cosine_similarity
from difflib import get_close_matches

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

@st.cache_resource
def load_model():
    return joblib.load("netflix_recommender.pkl")

model_data = load_model()

movies = model_data["movies"]
tfidf = model_data["tfidf"]
tfidf_matrix = model_data["tfidf_matrix"]

st.title("🎬 Movie Recommendation System")

st.write(
    "Discover movies similar to your favourite movie "
    "using Content-Based Filtering."
)

st.divider()

movie_titles = sorted(movies["title"].unique())

selected_movie = st.selectbox(
    "Select a Movie",
    movie_titles
)

number = st.slider(
    "Number of Recommendations",
    min_value=5,
    max_value=10,
    value=5
)

if st.button("Recommend Movies", type="primary"):

    movie_index = movies[
        movies["title"] == selected_movie
    ].index[0]

    scores = cosine_similarity(
        tfidf_matrix[movie_index],
        tfidf_matrix
    ).flatten()

    similar_indices = scores.argsort()[::-1]

    similar_indices = [
        i for i in similar_indices
        if i != movie_index
    ][:number]

    st.subheader("Recommended Movies")

    for i, index in enumerate(similar_indices, 1):

        movie = movies.iloc[index]

        st.markdown(f"### {i}. {movie['title']}")

        st.write(
            "**Release Year:**",
            movie["release_year"]
        )

        st.write(
            "**Genre:**",
            movie["listed_in"]
        )

        st.write(
            "**Description:**",
            movie["description"]
        )

        st.write(
            "**Similarity Score:**",
            round(float(scores[index]), 4)
        )

        st.divider()

st.caption(
    "Developed using Python, TF-IDF and Cosine Similarity."
)