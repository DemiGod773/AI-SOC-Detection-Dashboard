from flask import Flask, render_template, jsonify
from model import detect_anomalies, get_top_attackers
from logger import load_events

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/anomalies')
def anomalies():
    return jsonify(detect_anomalies())

@app.route('/top-attackers')
def top_attackers():
    return jsonify(get_top_attackers())

@app.route('/events')
def events():
    return jsonify(load_events())

if __name__ == "__main__":
    print("🚀 Starting SOC Dashboard...")
    app.run(debug=True)