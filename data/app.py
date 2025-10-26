from flask import Flask, jsonify, request, send_from_directory
import os
import sqlite3

app = Flask(__name__)
DB_FILE = "database.db"

# Create a table if not exists
def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS sensors (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    soil_moist REAL,
                    air_moist REAL,
                    air_heat REAL,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )''')
    conn.commit()
    conn.close()

@app.route('/data', methods=['GET'])
def get_data():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT * FROM sensors ORDER BY timestamp DESC LIMIT 10")
    rows = c.fetchall()
    conn.close()
    return jsonify(rows)

@app.route('/data', methods=['POST'])
def add_data():
    data = request.get_json()
    soil_moist = data.get('soil_moist')
    air_moist = data.get('air_moist')
    air_heat = data.get('air_heat')

    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("""
        INSERT INTO sensors (soil_moist, air_moist, air_heat)
        VALUES (?, ?, ?)
    """, (soil_moist, air_moist, air_heat))
    conn.commit()
    conn.close()
    return jsonify({"status": "ok"}), 201

# Serve frontend files
@app.route('/')
def serve_index():
    return send_from_directory(os.path.join(os.path.dirname(__file__), '../src'), 'index.html')

@app.route('/<path:path>')
def serve_static_files(path):
    return send_from_directory(os.path.join(os.path.dirname(__file__), '../src'), path)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
