# app/dashboard.py
import sys
import os
from pathlib import Path
import sqlite3
from flask import Flask, render_template, send_from_directory, abort, current_app

# ----------------------------------------
# Configuration et initialisation
# ----------------------------------------
BASE_DIR = Path(__file__).resolve().parent
ROOT_DIR = BASE_DIR.parent
sys.path.append(str(ROOT_DIR))

app = Flask(__name__, 
            template_folder=str(BASE_DIR / "templates"), 
            static_folder=str(ROOT_DIR / "app" / "static"))

# Chemin vers la base de données SQLite
DB_PATH = ROOT_DIR / "app" / "alerts.db"

# Dossier où sont stockées les vidéos
VIDEO_FOLDER = BASE_DIR / "static" / "videos"
VIDEO_FOLDER.mkdir(parents=True, exist_ok=True)

# Dossier des templates/images statiques
IMAGE_FOLDER = ROOT_DIR / "app" / "templates"

# ----------------------------------------
# Routes
# ----------------------------------------

@app.route('/')
def index():
    # Lecture des alertes depuis la BDD
    conn    = sqlite3.connect(str(DB_PATH))
    cursor  = conn.cursor()
    cursor.execute("SELECT * FROM alerts ORDER BY timestamp DESC")
    alerts_raw = cursor.fetchall()
    conn.close()

    # Nettoyage du chemin des fichiers pour ne garder que le nom
    alerts = []
    for alert in alerts_raw:
        filename    = Path(alert[4]).name
        alert_fixed = alert[:4] + (filename,)
        alerts.append(alert_fixed)

    return render_template("dashboard.html", alerts=alerts)


@app.route('/templates/<filename>')
def image(filename):
    # Sert les images / templates statiques
    return send_from_directory(str(IMAGE_FOLDER), filename)


@app.route('/download/<filename>')
def download(filename):
    # Téléchargement direct du fichier vidéo
    return send_from_directory(
        directory=str(VIDEO_FOLDER),
        filename=filename,
        as_attachment=True
    )


@app.route('/video/<filename>')
def video(filename):
    # Journalisation pour débogage
    app.logger.info(f"Tentative d’accès à la vidéo : {VIDEO_FOLDER}/{filename}")

    # Sécurité : n’autoriser que les .mp4
    if not filename.lower().endswith('.mp4'):
        app.logger.warning(f"Extension non autorisée : {filename}")
        abort(404)

    full_path = VIDEO_FOLDER / filename
    if not full_path.is_file():
        app.logger.error(f"Fichier introuvable : {full_path}")
        abort(404, description="Fichier vidéo introuvable")

    # send_from_directory gère les headers et le support des requêtes Range (206)
    return send_from_directory(
        str(VIDEO_FOLDER),
        filename,
        as_attachment=False
    )


# ----------------------------------------
# Lancement du serveur
# ----------------------------------------
if __name__ == '__main__':
    # debug=True active le rechargement auto et le logging détaillé
    app.run(debug=True, host='0.0.0.0', port=5000)
