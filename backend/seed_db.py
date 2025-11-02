import json
import psycopg2 

# Database connection parameters
DB_NAME = "telemetry_db"
DB_USER = "shahzaibawan" # <-- PUT YOUR Mac USERNAME IN HERE (e.g., "shahzaibawan")
DB_PASS = ""
DB_HOST = "localhost"
DB_PORT = "5432"


def seed_data():
    # Load the data from JSON file
    with open('src/data/mockTelemetryData.json') as f:
        data = json.load(f)

    # Connect to the database
    conn = psycopg2.connect(database=DB_NAME,
                            user=DB_USER,
                            password=DB_PASS,
                            host=DB_HOST,
                            port=DB_PORT)


    cur = conn.cursor()

    cur.execute("TRUNCATE TABLE race_data")
    # Create table
    for row in data:
        cur.execute(
            "INSERT INTO race_data (time, speed, gForce, voltage) VALUES (%s, %s, %s, %s)",
            (row['time'], row['speed'], row['gForce'], row['voltage'])
        )

    # save the changes
    conn.commit()


    cur.close()
    conn.close()

    print("Database has been seeded successfully!")

if __name__ == '__main__':
    if not DB_USER:
        print("!!! ERROR: Please open seed_db.py and set the DB_USER variable to your Mac's username.")
    else:
        seed_data()