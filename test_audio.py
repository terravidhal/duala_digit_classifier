import librosa
import numpy as np
import joblib
import os

MODEL_DIR = "model"

def extract_features(audio_path):
    audio, sr = librosa.load(audio_path, sr=16000)
    mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=20)
    return np.mean(mfcc.T, axis=0)

# Charger modèle + scaler
model = joblib.load(os.path.join(MODEL_DIR, "model.pkl"))
scaler = joblib.load(os.path.join(MODEL_DIR, "scaler.pkl"))

# Audio à tester
audio_path = "dataset/0/0V3.wav"  # change ici

features = extract_features(audio_path).reshape(1, -1)
features_scaled = scaler.transform(features)

prediction = model.predict(features_scaled)[0]
proba = model.predict_proba(features_scaled)[0]

print("\n🎤 AUDIO :", audio_path)
print("➡ Prédiction :", prediction)
print("➡ Probabilités :", proba)
