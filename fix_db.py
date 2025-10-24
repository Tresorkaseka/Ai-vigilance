import sqlite3
import os

# === Chemin vers la base de données ===
db_path = os.path.join("app", "alerts.db")

# === Connexion à la base ===
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# === Récupération et nettoyage des chemins ===
cursor.execute("SELECT id, video_path FROM alerts")
rows = cursor.fetchall()

for video_id, path in rows:
    filename = os.path.basename(path)  
    cursor.execute("UPDATE alerts SET video_path = ? WHERE id = ?", (filename, video_id))

conn.commit()
conn.close()
print(" Tous les chemins de vidéos ont été nettoyés.")
