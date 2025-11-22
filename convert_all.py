import os
import subprocess

DATASET_DIR = "dataset"

FFMPEG_PATH = r"C:\ffmpeg\bin\ffmpeg.exe"  # <-- ton chemin FFmpeg

def convert_m4a_to_wav(m4a_path):
    wav_path = m4a_path.replace(".m4a", ".wav")
    print("Converting:", m4a_path)

    subprocess.run([
        FFMPEG_PATH, "-y", "-i", m4a_path, wav_path
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    return wav_path

for root, dirs, files in os.walk(DATASET_DIR):
    for f in files:
        if f.lower().endswith(".m4a"):
            full = os.path.join(root, f)
            convert_m4a_to_wav(full)

print("\n✔ Conversion terminée ! Tous les fichiers WAV sont prêts.")
