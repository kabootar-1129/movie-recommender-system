import streamlit as st
import pickle
import pandas as pd

def recommend(movie):
    """Recommends 5 movies and returns their titles."""
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

# --- Load Data ---
try:
    movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
    movies = pd.DataFrame(movies_dict)
    similarity = pickle.load(open('similarity.pkl', 'rb'))
except FileNotFoundError:
    st.error("Model files not found. Please ensure 'movie_dict.pkl' and 'similarity.pkl' are present.")
    st.stop()

# --- UI Customization (Discord Theme) ---
st.set_page_config(layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

/* Core App Styling */
html, body, [class*="st-"] {
    background-color: #36393f; /* Discord's main dark background */
    color: #dcddde; /* Discord's light text color */
    font-family: 'Poppins', sans-serif;
}

/* Title style */
h1 {
    font-weight: 700;
    color: #ffffff;
    text-align: center;
    padding-bottom: 1rem;
}
.stSubheader {
    color: #7289da !important; /* Discord's "blurple" */
    text-align: center;
    font-weight: 600;
}

/* Select box label */
.stSelectbox label {
    color: #b9bbbe; /* Discord's muted text color */
    font-weight: 500;
    font-size: 1.1rem;
}

/* Button style - Updated "Ghost" Style */
.stButton > button {
    border: 2px solid #7289da; /* Outline with blurple color */
    border-radius: 5px;
    color: #7289da; /* Text color is blurple */
    background-color: transparent; /* Transparent background */
    padding: 10px 30px;
    font-weight: 600;
    transition: all 0.2s;
    width: 100%;
    margin-top: 1rem;
}
.stButton > button:hover {
    background-color: #7289da; /* Fill with blurple on hover */
    color: white; /* Text becomes white on hover */
}

/* Center the main content block */
.block-container {
    max-width: 600px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Style for recommended movie titles */
.recommendation-box {
    background-color: #2f3136; /* Discord's darker background */
    border-left: 5px solid #7289da;
    padding: 1rem;
    border-radius: 5px;
    margin-bottom: 0.5rem;
    color: #ffffff;
    font-weight: 500;
}

/* Style for the 'Recommended for you' text */
.recommendation-header {
    margin-top: 1.5rem; /* Reduced top margin */
    font-size: 1.2rem;
    font-weight: 600;
    color: #ffffff;
}
</style>
""", unsafe_allow_html=True)


# --- App Layout ---
st.title('Movie Recommendation System')
st.subheader("BY RACHIT RAWAT 😃")

selected_movie_name = st.selectbox(
    'ENTER THE NAME OF SIMILAR MOVIE YOU WANT',
    movies['title'].values
)

if st.button('Recommend'):
    recommendations = recommend(selected_movie_name)
    st.markdown('<p class="recommendation-header">Recommended for you:</p>', unsafe_allow_html=True)
    for i in recommendations:
        st.markdown(f'<div class="recommendation-box">{i}</div>', unsafe_allow_html=True)

