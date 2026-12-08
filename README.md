# 🎬 Movie Recommendation System

## 📌 Project Overview

The Movie Recommendation System is a Machine Learning project that recommends movies similar to a user's favourite movie using **Content-Based Filtering**.

The system analyzes movie genres, directors, cast members, countries, and descriptions to identify similar movies.

It uses TF-IDF Vectorization and Cosine Similarity to generate personalized movie recommendations through an interactive Streamlit web application.

## 🎯 Project Objectives

- Build an end-to-end Movie Recommendation System.
- Perform data preprocessing and feature engineering.
- Extract important movie features using TF-IDF.
- Calculate movie similarity using Cosine Similarity.
- Recommend the top 5–10 similar movies.
- Deploy the model using Streamlit.

## 📂 Dataset

**Dataset Name:** Netflix Movies and TV Shows

**Source:** Kaggle

**Dataset Link:** https://www.kaggle.com/datasets/shivamb/netflix-shows

The dataset contains information about Netflix movies and TV shows, including:

- Show ID
- Type
- Title
- Director
- Cast
- Country
- Release Year
- Rating
- Duration
- Listed In (Genres)
- Description

The project uses only movie records for recommendations.

## 🛠️ Technologies Used

- Python
- Google Colab
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- TF-IDF Vectorizer
- Cosine Similarity
- Joblib
- Streamlit
- Visual Studio Code
- GitHub

## ⚙️ Methodology

### 1. Data Collection
Downloaded the Netflix Movies and TV Shows dataset from Kaggle.

### 2. Data Preprocessing
- Selected only movie records.
- Removed duplicate movie titles.
- Handled missing values.
- Converted text features into lowercase.

### 3. Feature Engineering
Combined the following features:
- Genres
- Director
- Cast
- Country
- Description

### 4. Feature Extraction
Used TF-IDF Vectorizer to convert movie text information into numerical feature vectors.

### 5. Similarity Calculation
Applied Cosine Similarity to calculate similarity between movies.

### 6. Recommendation Generation
Generated the top 5–10 similar movie recommendations based on the selected movie.

### 7. Deployment
Developed an interactive web application using Streamlit.

## 🧠 Machine Learning Algorithm

**Content-Based Filtering**

The project uses:

- **TF-IDF:** Converts textual movie information into numerical vectors.
- **Cosine Similarity:** Measures similarity between movie feature vectors.

## ✨ Key Features

- Movie selection through a dropdown menu.
- Top 5–10 similar movie recommendations.
- Similarity score for each recommendation.
- Movie release year.
- Movie genres.
- Movie descriptions.
- Interactive Streamlit interface.

## 📁 Project Structure

```text
Movie_Recommendation_System/
│
├── app.py
├── netflix_recommender.pkl
├── netflix_titles.csv
├── requirements.txt
├── Movie_Recommendation.ipynb
└── README.md
```

## 🚀 Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Movie-Recommendation-System.git
```

### Step 2: Open Project Folder

```bash
cd Movie-Recommendation-System
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run Streamlit Application

```bash
streamlit run app.py
```

### Step 5: Access the Application

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## 📊 Model Evaluation

The recommendation system was tested using multiple movie titles.

Functional testing was performed to verify:
- Movie title selection.
- Recommendation generation.
- Similarity score calculation.
- Output display.

The five selected functional test cases passed in the recorded test run.

**Note:** Functional test pass rate is not the same as machine learning prediction accuracy.

## 🔮 Future Enhancements

- Add movie posters and trailers.
- Integrate movie ratings and reviews.
- Improve recommendation quality.
- Add user login and watchlists.
- Deploy the application online.

## 👩‍💻 Project Information

**Project Title:** Movie Recommendation System

**Domain:** Data Science and Machine Learning

**Recommendation Technique:** Content-Based Filtering

**Platform:** Google Colab and Visual Studio Code

**Deployment:** Streamlit

**Project:** Data Science – Week 4

## 🏁 Conclusion

This project demonstrates how Machine Learning and Natural Language Processing techniques can be used to develop a Movie Recommendation System.

By combining TF-IDF Vectorization and Cosine Similarity, the application recommends similar movies based on their content and provides an interactive user experience through Streamlit.

---

⭐ If you find this project useful, consider giving the repository a star!
