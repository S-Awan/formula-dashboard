from flask import Flask, jsonify
from flask_cors import CORS
import psycopg2
import psycopg2.extras

# configure database connection parameters
DB_NAME = "telemetry_db"
DB_USER = "shahzaibawan" # <-- PUT YOUR Mac USERNAME IN HERE (e.g., "shahzaibawan")
DB_PASS = ""
DB_HOST = "localhost"
DB_PORT = "5432"

app = Flask(__name__)
CORS(app)

# Connect to the PostgreSQL database
def get_db_connection():
    conn = psycopg2.connect(database=DB_NAME,
                            user=DB_USER,
                            password=DB_PASS,
                            host=DB_HOST,
                            port=DB_PORT)
    return conn

# Fetch telemetry data from the database
def fetch_telemetry_data():
    conn = get_db_connection()

    cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

    cur.execute("SELECT time, speed, gforce, voltage FROM race_data ORDER BY time ASC")

    data = cur.fetchall()

    cur.close()
    conn.close()

    return data

# API endpoint
@app.route('/api/telemetry', methods=['GET'])
def get_telemetry():
    if not DB_USER:
        return jsonify({"error": "DB_USER is not set in app.py"}), 500

    data = fetch_telemetry_data()

    return jsonify(data)

# This is the entry point to run the server
if __name__ == '__main__':
    if not DB_USER:
        print("!!! ERROR: Please open app.py and set the DB_USER variable to your Mac's username.")
    else:
        app.run(debug=True, port=5000)