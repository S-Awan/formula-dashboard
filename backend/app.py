from flask import Flask, jsonify, request
from flask_cors import CORS
import psycopg2
import psycopg2.extras
import pandas as pd
import io

# CONFIGURATION
DB_NAME = "telemetry_db"
DB_USER = "shahzaibawan" # <-- your Mac username
DB_PASS = ""
DB_HOST = "localhost"
DB_PORT = "5432"

# FLASK APP
app = Flask(__name__)
CORS(app)

# DATABASE FUNCTIONS
def get_db_connection():
    conn = psycopg2.connect(database=DB_NAME,
                            user=DB_USER,
                            password=DB_PASS,
                            host=DB_HOST,
                            port=DB_PORT)
    return conn

def fetch_telemetry_data():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute("SELECT time, speed, gforce, voltage FROM race_data ORDER BY time ASC")
    data = cur.fetchall()
    cur.close()
    conn.close()
    return data

# API ENDPOINTS
@app.route('/api/telemetry', methods=['GET'])
def get_telemetry():
    if not DB_USER:
        return jsonify({"error": "DB_USER is not set in app.py"}), 500
    data = fetch_telemetry_data()
    return jsonify(data)

@app.route('/api/upload', methods=['POST'])
def upload_file():
    if not DB_USER:
        return jsonify({"error": "DB_USER is not set in app.py"}), 500

    if 'telemetryFile' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['telemetryFile']
    
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    if file:
        try:
            csv_data = io.StringIO(file.stream.read().decode("UTF8"))
            df = pd.read_csv(csv_data)

            def standardize_header(header):
                return str(header).lower().replace(' ', '').replace('-', '')

            df.columns = [standardize_header(col) for col in df.columns]
            
            rename_map = {
                'time': 'time',
                'speed': 'speed',
                'gforce': 'gforce',
                'g': 'gforce',
                'voltage': 'voltage',
                'batteryvoltage': 'voltage'
            }
            
            df.rename(columns=rename_map, inplace=True)
            
            conn = get_db_connection()
            cur = conn.cursor()

            for index, row in df.iterrows():
                py_row = row.to_dict()
                cur.execute(
                    "INSERT INTO race_data (time, speed, gforce, voltage) VALUES (%s, %s, %s, %s)",
                    (py_row.get('time'), py_row.get('speed'), py_row.get('gforce'), py_row.get('voltage'))
                )
            
            conn.commit()
            cur.close()
            conn.close()
            
            return jsonify({"message": f"Successfully uploaded and processed {len(df)} rows."}), 201
        
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    return jsonify({"error": "File processing failed"}), 500


# NEW CLEAR DATA ENDPOINT
@app.route('/api/telemetry', methods=['DELETE'])
def clear_telemetry():
    if not DB_USER:
        return jsonify({"error": "DB_USER is not set in app.py"}), 500
    
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        
        cur.execute("TRUNCATE TABLE race_data") 
        
        conn.commit()
        cur.close()
        conn.close()
        
        return jsonify({"message": "Data cleared successfully"}), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# MAIN
if __name__ == '__main__':
    if not DB_USER:
        print("!!! ERROR: Please open app.py and set the DB_USER variable to your Mac's username.")
    else:
        app.run(debug=True, port=5000)