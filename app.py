from flask import Flask, render_template, request
import pandas as pd
import pickle
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Load data once at startup
df = pd.read_csv("manhwa_cleaned.csv")
cosine_sim = pickle.load(open("cosine_sim.pkl", "rb"))
indices = pd.Series(df.index, index=df["title"].str.lower())

def recommend(title, n=10):
    title = title.lower()
    if title not in indices:
        return None
    idx = indices[title]
    sim_scores = sorted(list(enumerate(cosine_sim[idx])),
                        key=lambda x: x[1], reverse=True)[1:n+1]
    manhwa_indices = [i[0] for i in sim_scores]
    results = df[["title", "score", "genres"]].iloc[manhwa_indices].copy()
    results["similarity"] = [round(i[1] * 100, 1) for i in sim_scores]
    return results.to_dict(orient="records")

@app.route("/", methods=["GET", "POST"])
def index():
    recommendations = None
    query = ""
    error = None
    
    if request.method == "POST":
        query = request.form.get("title", "")
        recommendations = recommend(query)
        if recommendations is None:
            error = f"'{query}' not found. Try another title."
    
    return render_template("index.html",
                           recommendations=recommendations,
                           query=query,
                           error=error)

if __name__ == "__main__":
    app.run(debug=True)