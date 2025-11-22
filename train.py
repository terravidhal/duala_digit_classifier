import os
import librosa
import numpy as np
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report
import joblib

DATASET_DIR = "dataset"
MODEL_DIR = "model"

# Créer dossier model/ s'il n'existe pas
os.makedirs(MODEL_DIR, exist_ok=True)

def extract_features(audio_path):
    audio, sr = librosa.load(audio_path, sr=16000)
    mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=20)
    return np.mean(mfcc.T, axis=0)  # vecteur 20D résumé


X, y = [], []

print("\n=== EXTRACTION DES FEATURES (MFCC) ===\n")

for label in os.listdir(DATASET_DIR):
    class_dir = os.path.join(DATASET_DIR, label)

    if not os.path.isdir(class_dir):
        continue

    for file in os.listdir(class_dir):
        if file.endswith(".wav"):
            filepath = os.path.join(class_dir, file)
            try:
                features = extract_features(filepath)
                X.append(features)
                y.append(int(label))
                print("OK:", filepath)
            except Exception as e:
                print("Erreur:", filepath, e)

X = np.array(X)
y = np.array(y)

print("\n=== NORMALISATION ===")
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("\n=== ENTRAÎNEMENT DU CLASSIFIEUR ===")
model = SVC(kernel='rbf', probability=True)
model.fit(X_scaled, y)

print("\n=== ÉVALUATION ===")
y_pred = model.predict(X_scaled)
print(classification_report(y, y_pred))

print("\n=== SAUVEGARDE DU MODÈLE ===")
joblib.dump(model, os.path.join(MODEL_DIR, "model.pkl"))
joblib.dump(scaler, os.path.join(MODEL_DIR, "scaler.pkl"))

print(f"\n🎉 Modèle entraîné et sauvegardé dans le dossier '{MODEL_DIR}/' !")
