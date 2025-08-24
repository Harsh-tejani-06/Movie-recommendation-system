import streamlit as st
import pickle
import pandas as pd

def guess(movie_name):
    # Find index of the selected movie
    movie_id = movie_df[movie_df['title'] == movie_name].index[0]
    
    # Get distances/similarities
    distance = similarity[movie_id]
    
    # Get top 5 similar movies (excluding the selected one itself)
    movies_list = sorted(list(enumerate(distance)), reverse=True, key=lambda x: x[1])[1:6]
    
    # Collect recommended movie titles
    recommended_movies = []
    for i in movies_list:
        recommended_movies.append(movie_df.iloc[i[0]]['title'])
    
    return recommended_movies

# Load data
movie_df = pd.DataFrame(pickle.load(open('movies_list_dict.pkl', 'rb')))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# Extract movie titles
movie_titles = movie_df['title'].values

# Streamlit app UI
st.title('Movie Recommendation System')

selected_movie = st.selectbox("Choose a movie:", movie_titles)

if st.button("Give recommendation"):
    suggested_movies = guess(selected_movie)
    st.subheader("Recommended Movies:")
    for movie in suggested_movies:
        st.write(movie)
