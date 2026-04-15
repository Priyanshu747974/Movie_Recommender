from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# load files
new_df = joblib.load("movies.pkl")        # your dataframe
similarity = joblib.load("similarity.pkl")

# recommendation function
def recommend(movie):
    if movie not in new_df['title'].values:
        return ["Movie not found"]

    movie_index = new_df[new_df['title'] == movie].index[0]
    distances = similarity[movie_index]

    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommendations = []
    for i in movie_list:
        recommendations.append(new_df.iloc[i[0]].title)

    return recommendations

# API endpoint
@app.get("/recommend")
def recommend_api(movie: str):
    result = recommend(movie)
    return {"recommendations": result}
    