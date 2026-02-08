from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "YOUR_NEWSAPI_KEY"   # 🔑 replace with your key
BASE_URL = "https://newsapi.org/v2/top-headlines"

@app.route("/", methods=["GET", "POST"])
def index():
    industry = "technology"  # default industry
    articles = []

    if request.method == "POST":
        industry = request.form.get("industry")

    params = {
        "category": industry,
        "language": "en",
        "apiKey": API_KEY
    }

    response = requests.get(BASE_URL, params=params)
    data = response.json()

    if data.get("status") == "ok":
        articles = data.get("articles", [])

    return render_template("index.html", articles=articles, industry=industry)

if __name__ == "__main__":
    app.run(debug=True)
