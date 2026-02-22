import streamlit as st
import pandas as pd
import requests
import time


def fetch_poster(movie_id):
   # response=requests.get('https://api.themoviedb.org/3/movie/{}?api_key=8a51d06d7f0781572ea88a9d15d83c22&language=en-US'.format(movie_id))
    #data=response.json()
    #return "https://image.tmdb.org/t/p/w500/"+data['poster_path']
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}"

        params = {
            "api_key": "8a51d06d7f0781572ea88a9d15d83c22",
            "language": "en-US"
        }

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(
            url,
            params=params,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        poster_path = data.get("poster_path")
        if poster_path:
            return "https://image.tmdb.org/t/p/w500/" + poster_path
        else:
            return "https://via.placeholder.com/500x750?text=No+Image"

    except Exception as e:
        print("Poster error:", e)
        return "https://via.placeholder.com/500x750?text=Error"

    except requests.exceptions.RequestException as e:
        print("Poster fetch failed:", e)
        return None
  

def recommend(movie):
     movie_index=movies[movies['title']==movie].index[0]
     distances=similarity[movie_index]
     movies_list=sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]
     recommended_movies=[]
     recommended_movies_posters=[]

     for i in movies_list:
       movie_id=movies.iloc[i[0]].movie_id
       recommended_movies.append(movies.iloc[i[0]].title)
       recommended_movies_posters.append(fetch_poster(movie_id))
       time.sleep(0.25)
     return recommended_movies,recommended_movies_posters



st.title('Movie Recommender System')
import pickle
similarity=pickle.load(open('similarity.pkl','rb'))
movies_dict=pickle.load(open('movies_dict.pkl','rb'))
movies=pd.DataFrame(movies_dict)
selected_movies_name = st.selectbox(
    "How would you like to be contacted?",
    movies['title'].values
)
if st.button('RECOMMEND'):
    names,posters=recommend(selected_movies_name)
    
    col1,col2,col3,col4=st.columns(4)
    with col1:
        st.text(names[0])
        st.image(posters[0])
    with col2:
        st.text(names[1])
        st.image(posters[1])
    with col3:
        st.text(names[2])
        st.image(posters[2])
    with col4:
        st.text(names[3])
        st.image(posters[3])
    