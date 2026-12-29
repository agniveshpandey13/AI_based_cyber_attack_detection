
# AI-Based Cyber Attack Detection and Alert System

## 1. Project Overview

This project is an educational Machine Learning application designed to identify suspicious network activity and classify potential cyberattacks.

It uses a Random Forest classification algorithm to analyse network traffic features and predict different categories of network activity.

## 2. Project Objectives

- Identify suspicious network activity.
- Classify different types of cyberattacks.
- Generate cybersecurity alerts.
- Maintain a history of detected events.
- Demonstrate the application of Artificial Intelligence in cybersecurity.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Flask | Web application framework |
| NumPy | Data generation and processing |
| Scikit-learn | Machine Learning |
| Random Forest | Classification algorithm |
| SQLite | Database |
| HTML/CSS | User interface |

## 4. Attack Categories

The application demonstrates classification of:

1. Normal Network Traffic
2. Brute Force Attack
3. Port Scanning
4. DoS Attack

## 5. System Architecture

Network Traffic Data
        |
        v
Feature Processing
        |
        v
Random Forest ML Model
        |
        v
Attack Classification
        |
        v
Alert Generation
        |
        v
Flask Dashboard and SQLite Database

## 6. Project Features

- Synthetic network traffic data generation.
- Machine Learning model training.
- Network activity classification.
- Cyberattack alerts.
- Prediction confidence display.
- Detection history storage.
- Web-based dashboard.

## 7. Project Installation

### Step 1: Clone the repository

git clone https://github.com/agniveshpandey13/AI_based_cyber_attack_detection.git

### Step 2: Open project directory

cd AI_based_cyber_attack_detection

### Step 3: Create virtual environment

python -m venv venv

### Step 4: Activate virtual environment

Windows PowerShell:

.\venv\Scripts\Activate.ps1

### Step 5: Install dependencies

python -m pip install -r requirements.txt

### Step 6: Run the application

python app.py

### Step 7: Open browser

http://127.0.0.1:5000

## 8. Future Enhancements

- Integration with real network traffic.
- Training using public cybersecurity datasets.
- Model performance evaluation.
- Graphical attack statistics.
- Advanced anomaly detection techniques.

## 9. Disclaimer

This project is developed for educational and research purposes. It uses synthetic training data and is not a validated production cybersecurity detection system.

