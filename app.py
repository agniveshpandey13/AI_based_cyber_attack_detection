
import sqlite3
import numpy as np

from flask import Flask, render_template, request
from sklearn.ensemble import RandomForestClassifier
from datetime import datetime

app = Flask(__name__)

# -----------------------------------
# 1. GENERATE SAMPLE TRAINING DATA
# -----------------------------------

def generate_sample_data():

    np.random.seed(42)

    data = []
    labels = []

    # Normal traffic
    for i in range(500):
        data.append([
            np.random.randint(5, 80),        # connections/min
            np.random.randint(0, 4),         # failed logins
            np.random.randint(1, 6),         # unique ports
            np.random.randint(1000, 50000),  # bytes/sec
            np.random.randint(10, 200)       # packets/sec
        ])
        labels.append("Normal")

    # Brute-force attack
    for i in range(300):
        data.append([
            np.random.randint(20, 150),
            np.random.randint(15, 80),
            np.random.randint(1, 9),
            np.random.randint(1000, 100000),
            np.random.randint(20, 300)
        ])
        labels.append("Brute Force Attack")

    # Port scanning
    for i in range(300):
        data.append([
            np.random.randint(100, 500),
            np.random.randint(0, 11),
            np.random.randint(15, 100),
            np.random.randint(5000, 150000),
            np.random.randint(100, 1000)
        ])
        labels.append("Port Scanning")

    # DoS-like traffic
    for i in range(300):
        data.append([
            np.random.randint(500, 2000),
            np.random.randint(0, 6),
            np.random.randint(1, 11),
            np.random.randint(100000, 5000000),
            np.random.randint(1000, 5000)
        ])
        labels.append("DoS Attack")

    return np.array(data), np.array(labels)


# -----------------------------------
# 2. TRAIN MACHINE LEARNING MODEL
# -----------------------------------

X, y = generate_sample_data()

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

print("AI Model trained successfully!")


# -----------------------------------
# 3. CREATE SQLITE DATABASE
# -----------------------------------

def create_database():

    conn = sqlite3.connect("cyber_security.db")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS detections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            connections INTEGER,
            failed_logins INTEGER,
            unique_ports INTEGER,
            bytes_per_sec INTEGER,
            packets_per_sec INTEGER,
            prediction TEXT,
            confidence REAL,
            timestamp TEXT
        )
    """)

    conn.commit()
    conn.close()


create_database()


# -----------------------------------
# 4. HOME PAGE
# -----------------------------------

@app.route("/")
def home():

    conn = sqlite3.connect("cyber_security.db")

    records = conn.execute("""
        SELECT * FROM detections
        ORDER BY id DESC
        LIMIT 20
    """).fetchall()

    conn.close()

    return render_template(
        "index.html",
        records=records,
        prediction=None,
        confidence=None
    )


# -----------------------------------
# 5. DETECT CYBER ATTACK
# -----------------------------------

@app.route("/detect", methods=["POST"])
def detect():

    connections = int(request.form["connections"])
    failed_logins = int(request.form["failed_logins"])
    unique_ports = int(request.form["unique_ports"])
    bytes_per_sec = int(request.form["bytes_per_sec"])
    packets_per_sec = int(request.form["packets_per_sec"])

    # Prepare input for ML model
    input_data = np.array([[
        connections,
        failed_logins,
        unique_ports,
        bytes_per_sec,
        packets_per_sec
    ]])

    # AI prediction
    prediction = model.predict(input_data)[0]

    # Prediction confidence
    probabilities = model.predict_proba(input_data)[0]
    confidence = round(max(probabilities) * 100, 2)

    # Store detection in database
    conn = sqlite3.connect("cyber_security.db")

    conn.execute("""
        INSERT INTO detections
        (connections, failed_logins, unique_ports,
         bytes_per_sec, packets_per_sec,
         prediction, confidence, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        connections,
        failed_logins,
        unique_ports,
        bytes_per_sec,
        packets_per_sec,
        prediction,
        confidence,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()

    records = conn.execute("""
        SELECT * FROM detections
        ORDER BY id DESC
        LIMIT 20
    """).fetchall()

    conn.close()

    return render_template(
        "index.html",
        records=records,
        prediction=prediction,
        confidence=confidence
    )


# -----------------------------------
# 6. RUN FLASK APPLICATION
# -----------------------------------

if __name__ == "__main__":
    app.run(debug=True)
