import os
import pandas as pd
import numpy as np
from flask import Flask, render_template, request, jsonify
import pickle
import csv

app = Flask(__name__)

# --- STEP 1: VERIFY FILES EXIST ---
required_files = [
    'Data/Training.csv', 
    'MasterData/symptom_Description.csv',
    'MasterData/Symptom_severity.csv',
    'MasterData/symptom_precaution.csv',
    'model.pkl',
    'label_encoder.pkl'
]

for file in required_files:
    if not os.path.exists(file):
        print(f"CRITICAL ERROR: The file '{file}' is missing! Please check your folders.")

# --- STEP 2: LOAD PRE-TRAINED MODEL ---
try:
    with open('model.pkl', 'rb') as f:
        clf = pickle.load(f)
    with open('label_encoder.pkl', 'rb') as f:
        le = pickle.load(f)
    print("✓ ML Model Loaded Successfully")
except Exception as e:
    print(f"Error loading ML model: {e}")
    clf = None
    le = None

# --- STEP 3: LOAD FEATURE COLUMNS ---
try:
    training = pd.read_csv('Data/Training.csv')
    cols = training.columns[:-1]
    print(f"✓ Feature columns loaded ({len(cols)} symptoms)")
except Exception as e:
    print(f"Error loading feature columns: {e}")
    cols = None

# --- STEP 4: LOAD DICTIONARIES ---
description_list = {}
severityDictionary = {}
precautionDictionary = {}

def load_master_data():
    try:
        with open('MasterData/symptom_Description.csv') as f:
            for row in csv.reader(f): description_list[row[0]] = row[1]
        with open('MasterData/Symptom_severity.csv') as f:
            for row in csv.reader(f): 
                if len(row) >= 2: severityDictionary[row[0]] = int(row[1])
        with open('MasterData/symptom_precaution.csv') as f:
            for row in csv.reader(f): precautionDictionary[row[0]] = row[1:]
        print("✓ Master Data Loaded Successfully")
    except Exception as e:
        print(f"Error loading MasterData: {e}")

load_master_data()

# --- STEP 4: ROUTES ---
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get_diseases", methods=["GET"])
def get_diseases():
    diseases = list(description_list.keys())
    return jsonify({"diseases": diseases})

@app.route("/get_symptoms", methods=["GET"])
def get_symptoms():
    symptoms = sorted(list(cols))
    symptom_data = [
        {
            "name": s,
            "severity": severityDictionary.get(s, 0),
            "description": description_list.get(s, "No description available."),
            "precautions": precautionDictionary.get(s, [])
        }
        for s in symptoms
    ]
    return jsonify({"symptoms": symptom_data})

@app.route("/get_symptom_info", methods=["POST"])
def get_symptom_info():
    data = request.json
    selected_symptoms = data.get("symptoms", [])
    symptom_details = []
    for s in selected_symptoms:
        symptom_details.append({
            "name": s,
            "severity": severityDictionary.get(s, 0),
            "description": description_list.get(s, "No description available."),
            "precautions": precautionDictionary.get(s, [])
        })
    return jsonify({"symptoms": symptom_details})

@app.route("/get_disease_info", methods=["POST"])
def get_disease_info():
    data = request.json
    disease = data.get("disease", "")
    
    if disease in description_list:
        return jsonify({
            "disease": disease,
            "description": description_list[disease],
            "precautions": precautionDictionary.get(disease, ["No specific precautions found."])
        })
    else:
        return jsonify({"error": "Disease not found"}), 404

@app.route("/predict", methods=["POST"])
def predict():
    if clf is None or le is None or cols is None:
        return jsonify({"error": "Model not loaded properly"}), 500
    
    data = request.json
    selected_symptoms = data.get("symptoms", [])
    days = int(data.get("days", 1))

    input_vector = np.zeros(len(cols))
    for s in selected_symptoms:
        if s in cols:
            idx = list(cols).index(s)
            input_vector[idx] = 1

    prediction = clf.predict([input_vector])
    disease = le.inverse_transform(prediction)[0]
    
    selected_symptom_details = []
    for s in selected_symptoms:
        selected_symptom_details.append({
            "name": s,
            "severity": severityDictionary.get(s, 0),
            "description": description_list.get(s, "No description available."),
            "precautions": precautionDictionary.get(s, [])
        })

    score = sum([severityDictionary.get(s, 0) for s in selected_symptoms])
    advice = "Consult a doctor." if (score * days) / (len(selected_symptoms) + 1) > 13 else "Follow precautions."

    return jsonify({
        "disease": disease,
        "description": description_list.get(disease, "No description available."),
        "precautions": precautionDictionary.get(disease, ["No specific precautions found."]),
        "advice": advice,
        "symptom_data": selected_symptom_details,
        "dataset_summary": {
            "selected_symptom_count": len(selected_symptoms),
            "average_severity": round(score / len(selected_symptoms), 1) if selected_symptoms else 0,
            "top_severity": max([severityDictionary.get(s, 0) for s in selected_symptoms]) if selected_symptoms else 0
        }
    })

if __name__ == "__main__":
    app.run(debug=True)