import streamlit as st
import pandas as pd
import pickle
import joblib

st.title("Movie Recommendation System")

with open('movies.pkl', 'rb') as m:
    movies = pickle.load(m)
    
similarity = joblib.load("similarity.joblib")

    
movie_name=movies['title'].values
def recommend(name_movie):
    movie_index = movies[movies['title'] == name_movie].index[0]
    print("Movie Index:", movie_index)

    recommendations = similarity[movie_index]
    print("Similarity Shape:", len(recommendations))

    movie_list = sorted(
        list(enumerate(recommendations)),
        key=lambda x: x[1],
        reverse=True
    )[1:6]

    print("Movie List:", movie_list)

    recommended_movies = []

    for i in movie_list:
        print("Index:", i[0], "Score:", i[1])
        print("Movie:", movies.iloc[i[0]]['title'])

        recommended_movies.append(movies.iloc[i[0]]['title'])

    print(recommended_movies)
    return recommended_movies
name_movie=st.selectbox("Select Your Movie Name", movie_name)

if st.button("Recommend"):
    r = recommend(name_movie)

    st.write("### The Recommended Movies are:")

    for movie in r:
        st.write(movie)