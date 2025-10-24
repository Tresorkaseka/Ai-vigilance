import sys
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
ROOT_DIR = BASE_DIR.parent
sys.path.append(str(ROOT_DIR))

import sqlite3
from datetime import datetime
import os

DB_PATH = os.path.join(ROOT_DIR, "app", "alerts.db")

def init_db():
    print(f"Init DB path: {DB_PATH}") 
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            violence_type TEXT,
            confidence REAL,
            video_path TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_event(violence_type, confidence, video_path):
    video_filename = os.path.basename(str(video_path))  
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        INSERT INTO alerts (timestamp, violence_type, confidence, video_path)
        VALUES (?, ?, ?, ?)
    """, (timestamp, violence_type, confidence, video_filename))
    conn.commit()
    conn.close()
