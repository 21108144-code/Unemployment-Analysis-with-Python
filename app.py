from flask import Flask, render_template, jsonify
import pandas as pd
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/data')
def get_data():
    # Load data to send to frontend if needed for interactive charts
    try:
        df = pd.read_csv("Unemployment in India.csv")
        # Basic cleaning for JSON
        df.columns = df.columns.str.strip()
        df.dropna(inplace=True)
        # Convert to dict
        data = df.to_dict(orient='records')
        return jsonify(data)
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    app.run(debug=True)
