import os
import pandas as pd
import numpy as np
import pickle
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn import preprocessing
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
import csv

print("=" * 60)
print("DISEASE PREDICTION MODEL TRAINING")
print("=" * 60)

# --- STEP 1: VERIFY FILES EXIST ---
print("\n[1/5] Verifying data files...")
required_files = [
    'Data/Training.csv', 
    'Data/Testing.csv',
    'MasterData/symptom_Description.csv',
    'MasterData/Symptom_severity.csv',
    'MasterData/symptom_precaution.csv'
]

for file in required_files:
    if not os.path.exists(file):
        print(f"❌ CRITICAL ERROR: The file '{file}' is missing!")
        exit(1)
    else:
        print(f"✓ {file}")

# --- STEP 2: LOAD TRAINING DATA ---
print("\n[2/5] Loading training data...")
try:
    training = pd.read_csv('Data/Training.csv')
    print(f"✓ Training data loaded: {training.shape[0]} samples, {training.shape[1]} features")
    
    # Extract features and target
    cols = training.columns[:-1]  # All columns except last
    x_train = training[cols]
    y_train = training['prognosis']
    
    print(f"✓ Features: {len(cols)} symptoms")
    print(f"✓ Unique diseases: {y_train.nunique()}")
    print(f"✓ Disease distribution:")
    for disease, count in y_train.value_counts().items():
        print(f"  - {disease}: {count} samples")
    
except Exception as e:
    print(f"❌ Error loading training data: {e}")
    exit(1)

# --- STEP 3: ENCODE TARGET LABELS ---
print("\n[3/5] Encoding disease labels...")
try:
    le = preprocessing.LabelEncoder()
    y_train_encoded = le.fit_transform(y_train)
    print(f"✓ Label encoder created with {len(le.classes_)} classes")
    print(f"✓ Disease classes: {list(le.classes_[:5])}...")
except Exception as e:
    print(f"❌ Error encoding labels: {e}")
    exit(1)

# --- STEP 4: TRAIN MODEL ---
print("\n[4/5] Training Random Forest Classifier (improved model)...")
try:
    # Using Random Forest for better accuracy
    clf = RandomForestClassifier(
        n_estimators=100,
        max_depth=20,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )
    clf.fit(x_train, y_train_encoded)
    print("✓ Random Forest model trained successfully")
    
    # Training accuracy
    train_pred = clf.predict(x_train)
    train_accuracy = accuracy_score(y_train_encoded, train_pred)
    print(f"✓ Training Accuracy: {train_accuracy * 100:.2f}%")
    
except Exception as e:
    print(f"❌ Error training model: {e}")
    exit(1)

# --- STEP 5: EVALUATE ON TEST DATA ---
print("\n[5/5] Evaluating on test data...")
try:
    testing = pd.read_csv('Data/Testing.csv')
    x_test = testing[cols]
    y_test = testing['prognosis']
    y_test_encoded = le.transform(y_test)
    
    test_pred = clf.predict(x_test)
    test_accuracy = accuracy_score(y_test_encoded, test_pred)
    
    print(f"✓ Test data loaded: {testing.shape[0]} samples")
    print(f"✓ Test Accuracy: {test_accuracy * 100:.2f}%")
    
    print("\nDetailed Classification Report:")
    print(classification_report(y_test_encoded, test_pred, target_names=le.classes_))
    
except Exception as e:
    print(f"❌ Error evaluating model: {e}")
    exit(1)

# --- STEP 6: SAVE MODEL ---
print("\n[6/5] Saving model and label encoder...")
try:
    with open('model.pkl', 'wb') as f:
        pickle.dump(clf, f)
    with open('label_encoder.pkl', 'wb') as f:
        pickle.dump(le, f)
    print("✓ Model saved as 'model.pkl'")
    print("✓ Label encoder saved as 'label_encoder.pkl'")
except Exception as e:
    print(f"❌ Error saving model: {e}")
    exit(1)

print("\n" + "=" * 60)
print("MODEL TRAINING COMPLETE!")
print("=" * 60)
print(f"\n✓ Final Test Accuracy: {test_accuracy * 100:.2f}%")
print("✓ Model is ready for use in Flask app")
print("\n" + "=" * 60)
