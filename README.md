Movie Recommendation System
This project is a content-based movie recommendation system built with Python and Streamlit. The application recommends a list of 5 movies that are most similar to a movie selected by the user.

Live Demo
You can interact with the live application here: [Link to your deployed Streamlit app]

How It Works
The recommendation logic is based on content-based filtering. The model finds movies that are similar by comparing their key attributes, including:

Genres

Keywords

Overview

Main Cast (Top 3 Actors)

Director

These attributes are combined into a single "tags" vector for each movie. The similarity between these vectors is then calculated using the cosine similarity metric.

Project Structure
This repository contains two main components:

The Streamlit Application (appp.py): This is the code for the interactive web application. It loads the pre-processed data and the similarity model to provide real-time recommendations.

The Model Building Notebook (movierecommander.ipynb): This Jupyter Notebook contains all the data cleaning, preprocessing, feature engineering, and model building steps. It shows the complete workflow from the raw TMDB 5000 dataset to the final similarity matrix.

Key Files
appp.py: The main script to run the Streamlit web application.

movierecommander.ipynb: The Jupyter Notebook with the data science workflow.

movie_dict.pkl & similarity.pkl: Pre-processed data and the similarity matrix used by the app.

requirements.txt: The necessary Python libraries to run the project.

How to Run This Project Locally
Clone the repository:

git clone https://github.com/your-username/movie-recommender-app.git

Navigate to the project directory:

cd movie-recommender-app

Install the required libraries:

pip install -r requirements.txt

Run the Streamlit app:

streamlit run appp.py
