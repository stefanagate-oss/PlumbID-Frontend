import os
import pandas as pd
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Load data (CSV from Google Sheets)
DATA_URL = os.getenv("GOOGLE_SHEET_CSV_URL", "")
if DATA_URL:
    data = pd.read_csv(DATA_URL)
else:
    data = None

@app.route('/health')
def health():
    return jsonify({"status": "ok"})

@app.route('/search')
def search():
    query = request.args.get('q', '').strip().lower()
    if not query:
        return jsonify({"error": "No query provided"}), 400

    if data is None:
        return jsonify({"error": "No data loaded on server"}), 500

    try:
        matches = data[data.apply(lambda row: row.astype(str).str.lower().str.contains(query).any(), axis=1)]

        results = matches.to_dict(orient="records")

        return jsonify({
            "query": query,
            "count": len(results),
            "results": results
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
