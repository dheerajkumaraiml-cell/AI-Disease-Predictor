import requests
import json

BASE_URL = "http://127.0.0.1:5000"

print("=" * 60)
print("TESTING CHATBOT API ENDPOINTS")
print("=" * 60)

# Test 1: Get Diseases
print("\n[TEST 1] Getting list of diseases...")
try:
    response = requests.get(f"{BASE_URL}/get_diseases")
    if response.status_code == 200:
        diseases = response.json()['diseases']
        print(f"✓ Success! Retrieved {len(diseases)} diseases")
        print(f"  Sample diseases: {diseases[:5]}")
    else:
        print(f"❌ Failed with status code {response.status_code}")
except Exception as e:
    print(f"❌ Error: {e}")

# Test 2: Get Symptoms
print("\n[TEST 2] Getting list of symptoms...")
try:
    response = requests.get(f"{BASE_URL}/get_symptoms")
    if response.status_code == 200:
        symptoms_data = response.json()['symptoms']
        print(f"✓ Success! Retrieved {len(symptoms_data)} symptoms")
        print(f"  Sample symptom: {symptoms_data[0]}")
    else:
        print(f"❌ Failed with status code {response.status_code}")
except Exception as e:
    print(f"❌ Error: {e}")

# Test 3: Get Symptom Info
print("\n[TEST 3] Getting info for specific symptoms...")
try:
    payload = {"symptoms": ["itching", "skin_rash", "nodal_skin_eruptions"]}
    response = requests.post(f"{BASE_URL}/get_symptom_info", json=payload)
    if response.status_code == 200:
        symptoms_info = response.json()['symptoms']
        print(f"✓ Success! Retrieved info for {len(symptoms_info)} symptoms")
        for symptom in symptoms_info:
            print(f"  - {symptom['name']}: severity={symptom['severity']}")
    else:
        print(f"❌ Failed with status code {response.status_code}")
except Exception as e:
    print(f"❌ Error: {e}")

# Test 4: Predict Disease
print("\n[TEST 4] Testing disease prediction...")
try:
    # Fungal infection indicators
    payload = {"symptoms": ["itching", "skin_rash", "nodal_skin_eruptions"], "days": 1}
    response = requests.post(f"{BASE_URL}/predict", json=payload)
    if response.status_code == 200:
        result = response.json()
        print(f"✓ Success! Prediction complete")
        print(f"  Predicted Disease: {result['disease']}")
        print(f"  Description: {result['description'][:100]}...")
        print(f"  Advice: {result['advice']}")
        print(f"  Symptoms Count: {result['dataset_summary']['selected_symptom_count']}")
        print(f"  Average Severity: {result['dataset_summary']['average_severity']}")
    else:
        print(f"❌ Failed with status code {response.status_code}")
        print(f"  Response: {response.text}")
except Exception as e:
    print(f"❌ Error: {e}")

# Test 5: Get Disease Info
print("\n[TEST 5] Getting info for a specific disease...")
try:
    payload = {"disease": "Allergy"}
    response = requests.post(f"{BASE_URL}/get_disease_info", json=payload)
    if response.status_code == 200:
        disease_info = response.json()
        print(f"✓ Success! Retrieved disease info")
        print(f"  Disease: {disease_info['disease']}")
        print(f"  Description: {disease_info['description'][:100]}...")
        print(f"  Precautions: {len(disease_info['precautions'])} items")
    else:
        print(f"❌ Failed with status code {response.status_code}")
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "=" * 60)
print("ALL TESTS COMPLETED!")
print("=" * 60)
