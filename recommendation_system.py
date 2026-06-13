import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies = pd.read_csv("movies.csv")

cv = CountVectorizer()
matrix = cv.fit_transform(movies["genre"])

similarity = cosine_similarity(matrix)

movie_name = input("Enter movie name: ")

if movie_name in movies["title"].values:

    index = movies[movies["title"] == movie_name].index[0]

    scores = list(enumerate(similarity[index]))

    sorted_movies = sorted(
        scores,
        key=lambda x: x[1],
        reverse=True
    )

    print("\nRecommended Movies:\n")

    for movie in sorted_movies[1:6]:
        print(movies.iloc[movie[0]].title)

else:
    print("Movie not found")