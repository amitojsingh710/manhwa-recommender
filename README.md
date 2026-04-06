# Manhwa Recommendation System

A content-based recommendation system that suggests manhwa titles similar to ones you already enjoy.
Built using TF-IDF vectorization and cosine similarity on data scraped from MyAnimeList via the Jikan API.

## How It Works

1. Each manhwa's genres, themes, and synopsis are combined into a single text representation
2. TF-IDF converts this text into numerical vectors
3. Cosine similarity measures how close any two manhwas are to each other
4. Given a title, the system returns the top 10 most similar manhwas

## Dataset

- Source: [MyAnimeList](https://myanimelist.net/) via the [Jikan API v4](https://jikan.moe/)
- ~1200 manhwa titles scraped and filtered by popularity
- Fields: title, genres, themes, synopsis, score, chapters, members

## Tech Stack

- Python, Scikit-learn, Pandas, Flask
- TF-IDF Vectorization + Cosine Similarity

## Run Locally

1. Clone the repo

