# app/main.py
import sys
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
ROOT_DIR = BASE_DIR.parent
sys.path.append(str(ROOT_DIR))
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent  
VIDEO_DIR = BASE_DIR / "static" / "videos"
VIDEO_DIR.mkdir(parents=True, exist_ok=True)  

import cv2
import numpy as np
import os
import time
from collections import deque
from datetime import datetime
from tensorflow.keras.models import load_model
from tensorflow.keras.layers import DepthwiseConv2D as OriginalDepthwiseConv2D
from utils.database import save_event
from utils.alert_system import send_alert
from utils.video_utils import save_video_clip
import pygame

# === INIT AUDIO ALARM ===
pygame.mixer.init()
pygame.mixer.music.load("alarm.mp3") 

# === CHARGEMENT DU MODÈLE ===
class CustomDepthwiseConv2D(OriginalDepthwiseConv2D):
    def __init__(self, *args, **kwargs):
        kwargs.pop('groups', None)
        super().__init__(*args, **kwargs)
        

# Chemin absolu vers le fichier H5
base_dir = os.path.abspath(os.path.dirname(__file__))
model_path = os.path.join(base_dir, "..", "models", "final_modelssss.keras")

# Charger le modèle avec les objets personnalisés
model = load_model(model_path, custom_objects={'DepthwiseConv2D': CustomDepthwiseConv2D})

# === FONCTION DE PRÉTRAITEMENT ===
def preprocess_frame(frame):
    resized = cv2.resize(frame, (224, 224))
    normalized = resized / 255.0
    return np.expand_dims(normalized, axis=0)

# === BUFFER VIDÉO ===
BUFFER_SIZE = 100  
buffer = deque(maxlen=BUFFER_SIZE)
  
# === CAPTURE VIDÉO ===

USE_WEBCAM = False  

cap = cv2.VideoCapture(2)

if not cap.isOpened():
    source = "webcam" if USE_WEBCAM else "vidéo"
    print(f"Erreur : impossible d'ouvrir la {source}.")
    exit()

incident_detected = False
frames_after_incident = 0
AFTER_FRAMES = 50  

while True:
    ret, frame = cap.read()
    if not ret:
        break

    buffer.append(frame.copy())
    input_data = preprocess_frame(frame)
    prediction = model.predict(input_data, verbose=0)[0]

    label = "Violent" if (prediction[0] > 0.9 if len(prediction) == 1 else np.argmax(prediction) == 1) else "Non violent"
    confidence = float(prediction[0]) if len(prediction) == 1 else float(np.max(prediction))

    # === SI VIOLENCE DÉTECTÉE ===
    if label == "Violent" and not incident_detected and confidence > 0.9:
        incident_detected = True
        frames_after_incident = AFTER_FRAMES
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"incident_{timestamp}.mp4"
        output_path = VIDEO_DIR / filename
        output_path_str = str(output_path)
dtlf

        # === ALARME SONORE ===
        pygame.mixer.music.play()

        # === SAUVEGARDE DE LA VIDÉO ===
        save_video_clip(buffer, cap, output_path, extra_frames=AFTER_FRAMES)

        # === SAUVEGARDE DANS BASE DE DONNÉES ===
        save_event("Violent", confidence, filename)



        # === ENVOI D'ALERTE ===
        send_alert("Violent", confidence, output_path)

    # === SUIVI APRÈS INCIDENT ===
    if incident_detected:
        frames_after_incident -= 1
        if frames_after_incident <= 0:
            incident_detected = False

    # === AFFICHAGE ===
    # Déterminer le message à afficher selon la confiance
    if label == "Violent" and confidence < 0.8:
        display_text = f"Mouvement suspect ({confidence:.2f})"
        color = (0, 165, 255)  # Orange
    else:
        display_text = f"{label} ({confidence:.2f})"
        color = (0, 0, 255) if label == "Violent" else (0, 255, 0)

    # Affichage sur le frame
    cv2.putText(frame, display_text, (20, 40), 
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, color, 2)

    cv2.imshow("Détection de Violence", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
