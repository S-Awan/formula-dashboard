from flask import Flask, jsonify
from flask_cors import CORS
import json

app = Flask(__name__)

CORS(app)

# load our mock data
def load_telemetry_data():
    with open('src/data/mockTelemetryData.json') as f:
        data = json.load(f)
    return data

# Define our API endpoint
@app.route('/api/telemetry', methods=['GET'])
def get_telemetry():
    # Load the data
    data = load_telemetry_data()

    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True, port=5000)