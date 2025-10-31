import os
from flask import Flask, request, jsonify
import pandas as pd

app = Flask(__name__)

DATA_URL = os.getenv('GOOGLE_SHEET_CSV_URL', '')

data = pd.read_csv(DATA_URL)

@app.route("/")
def home():
    return jsonify({
        "api": "PlumbID API",
        "endpoints": {
            "/health": "GET - Health check",
            "/search?q=<query>": "GET - Search parts (returns top 10)"
        }
    })

@app.route("/health")
def health():
    return {"status": "ok"}

@app.route("/search")
def search():
    q = request.args.get("q", "").lower()
    if not q:
        return jsonify([])

    matches = data[data.apply(lambda row: row.astype(str).str.lower().str.contains(q).any(), axis=1)]

    if matches.empty:
        return jsonify([])

    return jsonify(matches.head(10).to_dict(orient="records"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
