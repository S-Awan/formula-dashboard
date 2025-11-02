from flask import Flask, jsonify, request # Import request
from flask_cors import CORS
import psycopg2
import psycopg2.extras
import pandas as pd # Import Pandas
import io # Used to read the file in memory

# --- CONFIGURATION ---
DB_NAME = "telemetry_db"
DB_USER = "shahzaibawan" # <-- PUT YOUR Mac USERNAME IN HERE (e.g., "shahzaibawan")
DB_PASS = ""
DB_HOST = "localhost"
DB_PORT = "5432"

# --- FLASK APP ---
app = Flask(__name__)
CORS(app)

# --- DATABASE FUNCTIONS ---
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

# --- API ENDPOINTS ---

# GET endpoint (our original one)
@app.route('/api/telemetry', methods=['GET'])
def get_telemetry():
    if not DB_USER:
        return jsonify({"error": "DB_USER is not set in app.py"}), 500
    data = fetch_telemetry_data()
    return jsonify(data)

#
# --- NEW UPLOAD ENDPOINT ---
#
@app.route('/api/upload', methods=['POST'])
def upload_file():
    if not DB_USER:
        return jsonify({"error": "DB_USER is not set in app.py"}), 500

    # 1. Check if the file is in the request
    if 'telemetryFile' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['telemetryFile']
    
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    if file:
        try:
            # 2. Read the file into a Pandas DataFrame
            # We use io.StringIO to read the file stream as if it were a text file
            csv_data = io.StringIO(file.stream.read().decode("UTF8"))
            df = pd.read_csv(csv_data)

            # 3. Clean the data (IMPORTANT!)
            #    This is a simple example. We'll just rename columns to match our DB.
            #    We assume the CSV columns are 'Time', 'Speed', 'GForce', 'Voltage'
            
            # Make all columns lowercase to be safe
            df.columns = [col.lower() for col in df.columns]

            # Rename to match our database
            df.rename(columns={
                'gforce': 'gforce', 
                'time': 'time', 
                'speed': 'speed',
                'voltage': 'voltage'
            }, inplace=True)
            
            # 4. Connect to the DB
            conn = get_db_connection()
            cur = conn.cursor()

            # 5. Insert each row from the DataFrame into the database
            for index, row in df.iterrows():
                # Convert the Pandas/NumPy row to a standard Python dictionary
                py_row = row.to_dict() 

                cur.execute(
                    "INSERT INTO race_data (time, speed, gforce, voltage) VALUES (%s, %s, %s, %s)",
                    # Modified to read np data
                    (py_row.get('time'), py_row.get('speed'), py_row.get('gforce'), py_row.get('voltage'))
                )
            
            conn.commit()
            cur.close()
            conn.close()
            
            return jsonify({"message": f"Successfully uploaded and processed {len(df)} rows."}), 201
        
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    return jsonify({"error": "File processing failed"}), 500


# --- RUN THE APP ---
if __name__ == '__main__':
    if not DB_USER:
        print("!!! ERROR: Please open app.py and set the DB_USER variable to your Mac's username.")
    else:
        app.run(debug=True, port=5000)