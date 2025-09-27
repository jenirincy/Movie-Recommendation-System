from flask import Flask, render_template, request
import joblib

# Load similarity matrix
similarity_df = joblib.load("similarity_compressed.pkl")
app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    recommendations = None
    if request.method == "POST":
        movie = request.form["movie"]
        if movie in similarity_df.index:
            similar_scores = similarity_df[movie].sort_values(ascending=False)
            recommendations = similar_scores.iloc[1:6].index.tolist()
        else:
            recommendations = ["Movie not found in dataset"]
    return render_template("index.html", recommendations=recommendations)

if __name__ == "__main__":
    app.run(debug=True)
