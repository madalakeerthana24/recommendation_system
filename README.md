# Movie Recommendation System

## 📌 Project Overview

This project is a Content-Based Movie Recommendation System developed using Python and Machine Learning techniques. The system recommends movies similar to the movie entered by the user based on genre similarity.

The recommendation engine uses CountVectorizer and Cosine Similarity to analyze movie genres and generate personalized recommendations.

---

## 🎯 Objective

To build a recommendation system that suggests movies to users based on their interests and preferences.

---

## 🚀 Features

* User-friendly movie recommendation system
* Content-based filtering approach
* Uses machine learning techniques
* Recommends similar movies instantly
* Simple and efficient implementation

---

## 🛠️ Technologies Used

* Python
* Pandas
* Scikit-learn
* CountVectorizer
* Cosine Similarity

---

## 📂 Dataset

The project uses a CSV file containing movie titles and genres.

Example:

| Title        | Genre            |
| ------------ | ---------------- |
| Avatar       | Action Sci-Fi    |
| Titanic      | Romance Drama    |
| Interstellar | Sci-Fi Adventure |

---

## ⚙️ Working

1. Load movie data from the CSV file.
2. Convert movie genres into numerical vectors using CountVectorizer.
3. Calculate similarity scores using Cosine Similarity.
4. Accept a movie name from the user.
5. Recommend similar movies based on genre similarity.

---

## ▶️ How to Run

1. Install required libraries:

```bash
pip install pandas scikit-learn
```

2. Run the program:

```bash
python recommendation_system.py
```

3. Enter a movie name when prompted.

Example:

```text
Enter movie name: Titanic
```

Output:

```text
Recommended Movies:

The Notebook
Avatar
Interstellar
Inception
The Martian
```

---

## 🌍 Applications

* Netflix movie recommendations
* Amazon product recommendations
* Spotify music recommendations
* YouTube video recommendations
* E-commerce platforms

---

## 🔮 Future Enhancements

* Larger movie dataset
* Movie posters and ratings
* Web-based interface using Streamlit
* Personalized user profiles
* Hybrid recommendation system

---

## 👩‍💻 Author

Madala Sri Rama Satya Keerthana

B.Tech – Artificial Intelligence

CodSoft Artificial Intelligence Internship
