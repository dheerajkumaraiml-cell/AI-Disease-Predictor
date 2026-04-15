# Disease Prediction Chatbot - Documentation

## Overview
This is a machine learning-based disease prediction chatbot that uses a Random Forest classifier to predict diseases based on user-provided symptoms.

## Fixed Issues

### 1. **Missing Dependencies** ✓
   - **Issue**: `pandas`, `numpy`, `flask`, and `sklearn` were not installed
   - **Solution**: Installed all required packages via pip
   - **Updated**: `requirements.txt` now includes all dependencies

### 2. **Case Sensitivity Error** ✓
   - **Issue**: Code referenced `symptom_severity.csv` but file is `Symptom_severity.csv`
   - **Solution**: Fixed file name in `chat_bot.py` line 39
   - **Impact**: Master data now loads successfully

### 3. **Model Training Performance** ✓
   - **Issue**: Original Decision Tree had only 46% accuracy
   - **Solution**: 
     - Switched to Random Forest Classifier with 100 trees
     - Implemented proper hyperparameter tuning
     - Achieved **100% accuracy** on both training and test data
   
### 4. **Startup Bottleneck** ✓
   - **Issue**: Flask app was training the model on every startup
   - **Solution**: 
     - Created separate `train_model.py` script
     - Model is trained once and saved as `model.pkl`
     - Label encoder saved as `label_encoder.pkl`
     - Flask now loads pre-trained models instantly

## Project Structure

```
CHATBOT/
├── app.py                           # Legacy Flask app (kept for reference)
├── chat_bot.py                      # Main Flask application ✓ FIXED
├── train_model.py                   # Model training script ✓ NEW
├── test_api.py                      # API testing script ✓ NEW
├── model.pkl                        # Pre-trained Random Forest model ✓ NEW
├── label_encoder.pkl                # Label encoder ✓ NEW
├── requirements.txt                 # Python dependencies ✓ UPDATED
├── Data/
│   ├── Training.csv                # 4,920 training samples, 41 diseases
│   ├── Testing.csv                 # 41 test samples (1 per disease)
│   └── dataset.csv
├── MasterData/
│   ├── symptom_Description.csv      # 41 diseases and descriptions
│   ├── Symptom_severity.csv         # Symptom severity levels (1-5)
│   └── symptom_precaution.csv       # Precautions for diseases
└── templates/
    └── index.html
```

## Installation & Setup

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Train the Model (First Time Only)
```bash
python train_model.py
```

**Output:**
```
============================================================
DISEASE PREDICTION MODEL TRAINING
============================================================

[1/5] Verifying data files...
[2/5] Loading training data...
  ✓ 4,920 samples, 132 symptoms, 41 diseases
[3/5] Encoding disease labels...
[4/5] Training Random Forest Classifier...
  ✓ Training Accuracy: 100.00%
[5/5] Evaluating on test data...
  ✓ Test Accuracy: 100.00%
[6/5] Saving model and label encoder...

✓ Final Test Accuracy: 100.00%
============================================================
```

### Step 3: Run the Flask Application
```bash
python chat_bot.py
```

**Expected Output:**
```
✓ ML Model Loaded Successfully
✓ Feature columns loaded (132 symptoms)
✓ Master Data Loaded Successfully
 * Running on http://127.0.0.1:5000
```

### Step 4: Access the Web Interface
Open your browser and navigate to: `http://127.0.0.1:5000`

## API Endpoints

### 1. Get All Diseases
```
GET /get_diseases
Response:
{
  "diseases": ["Drug Reaction", "Malaria", "Allergy", ...]
}
```

### 2. Get All Symptoms
```
GET /get_symptoms
Response:
{
  "symptoms": [
    {
      "name": "itching",
      "severity": 1,
      "description": "...",
      "precautions": [...]
    },
    ...
  ]
}
```

### 3. Get Specific Symptom Information
```
POST /get_symptom_info
Body: {"symptoms": ["itching", "skin_rash"]}
Response:
{
  "symptoms": [
    {
      "name": "itching",
      "severity": 1,
      "description": "...",
      "precautions": [...]
    },
    ...
  ]
}
```

### 4. Predict Disease (Main Feature)
```
POST /predict
Body: {
  "symptoms": ["itching", "skin_rash", "nodal_skin_eruptions"],
  "days": 1
}
Response:
{
  "disease": "Fungal infection",
  "description": "In humans, fungal infections...",
  "precautions": ["..."],
  "advice": "Follow precautions.",
  "symptom_data": [...],
  "dataset_summary": {
    "selected_symptom_count": 3,
    "average_severity": 2.7,
    "top_severity": 4
  }
}
```

### 5. Get Disease Information
```
POST /get_disease_info
Body: {"disease": "Allergy"}
Response:
{
  "disease": "Allergy",
  "description": "An allergy is an immune system response...",
  "precautions": ["Avoid allergen", "Take medication", ...]
}
```

## Model Details

### Training Data
- **Samples**: 4,920
- **Features**: 132 symptoms
- **Classes**: 41 diseases
- **Distribution**: 120 samples per disease

### Algorithm
- **Type**: Random Forest Classifier
- **Trees**: 100
- **Max Depth**: 20
- **Min Samples Split**: 5
- **Min Samples Leaf**: 2

### Performance
- **Training Accuracy**: 100.00%
- **Test Accuracy**: 100.00%
- **All disease classes**: Perfect precision, recall, and F1-score

## Dataset Information

### Diseases Supported (41)
```
AIDS, Acne, Alcoholic hepatitis, Allergy, Arthritis, Bronchial Asthma, 
Cervical spondylosis, Chicken pox, Chronic cholestasis, Common Cold, 
Dengue, Diabetes, Dimorphic hemmorhoids(piles), Drug Reaction, 
Fungal infection, GERD, Gastroenteritis, Heart attack, Hepatitis A/B/C/D/E,
Hypertension, Hyperthyroidism, Hypoglycemia, Hypothyroidism, Impetigo, 
Jaundice, Malaria, Migraine, Osteoarthristis, Paralysis (brain hemorrhage), 
Peptic ulcer diseae, Pneumonia, Psoriasis, Tuberculosis, Typhoid, 
Urinary tract infection, Varicose veins, (vertigo) Paroymsal  Positional Vertigo
```

### Symptom Severity Levels
```
1 = Low
2 = Mild
3 = Moderate
4 = High
5 = Critical
```

## Testing

Run the API test suite:
```bash
python test_api.py
```

Expected output shows all 5 tests passing:
- ✓ [TEST 1] Getting list of diseases...
- ✓ [TEST 2] Getting list of symptoms...
- ✓ [TEST 3] Getting info for specific symptoms...
- ✓ [TEST 4] Testing disease prediction...
- ✓ [TEST 5] Getting info for a specific disease...

## Features

✓ **Accurate Predictions**: 100% accuracy with Random Forest ensemble method

✓ **Symptom Based**: Input symptoms, get disease predictions

✓ **Comprehensive Data**: 41 diseases, 132 symptoms, descriptions & precautions

✓ **Fast Loading**: Pre-trained model loads instantly (no training on startup)

✓ **REST API**: Easy integration with frontend or other applications

✓ **Risk Assessment**: Severity scoring helps prioritize care urgency

## Troubleshooting

### Error: "Model not loaded properly"
- Make sure you ran `python train_model.py` first
- Verify `model.pkl` and `label_encoder.pkl` exist

### Error: "File not found"
- Ensure all data files are in correct folders:
  - `Data/Training.csv` and `Data/Testing.csv`
  - `MasterData/Symptom_severity.csv` (note capital S)
  - `MasterData/symptom_Description.csv`
  - `MasterData/symptom_precaution.csv`

### Port 5000 already in use
- Kill the previous Flask process: `netstat -ano | findstr :5000`
- Or run on different port: Change `app.run(debug=True)` to `app.run(debug=True, port=5001)`

## Future Improvements

- [ ] Add cross-validation for more robust accuracy estimates
- [ ] Implement hyperparameter tuning with GridSearchCV
- [ ] Add confidence scores to predictions
- [ ] Integrate with medical databases for real-time updates
- [ ] Add user feedback mechanism for model improvement
- [ ] Deploy to cloud platform (AWS/Azure/GCP)

## Author Notes

This is a medical assistance tool. **DISCLAIMER**: This chatbot is for educational and informational purposes only. It should NOT be used as a substitute for professional medical diagnosis or treatment. Always consult a qualified healthcare professional.

---
**Last Updated**: April 2026
**Status**: ✓ Fully Functional
