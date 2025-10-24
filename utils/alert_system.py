import os
import smtplib
from email.message import EmailMessage
from telegram import Bot
from telegram.error import TelegramError
from telegram.utils.request import Request

# === CONFIG ===
EMAIL_ADDRESS    = ""
EMAIL_PASSWORD   = ""
TO_EMAIL         = ""

TELEGRAM_TOKEN   = ""
TELEGRAM_CHAT_ID = ""

def send_alert(violence_type: str, confidence: float, video_path: str):
    try:
        # === Envoi par e-mail ===
        msg = EmailMessage()
        msg['Subject'] = f"⚠️ Alerte : {violence_type}"
        msg['From']    = EMAIL_ADDRESS
        msg['To']      = TO_EMAIL
        msg.set_content(
            f"Un acte de violence a été détecté avec une confiance de {confidence:.2f}.\n"
            f"Vidéo : {os.path.basename(video_path)}"
        )

        with open(video_path, 'rb') as f:
            msg.add_attachment(
                f.read(),
                maintype='video',
                subtype='mp4',
                filename=os.path.basename(video_path)
            )

        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)
        print(" Alerte envoyée par e-mail.")

        # === Envoi sur Telegram ===
        req = Request(
            connect_timeout=10,   
            read_timeout=30,     
            con_pool_size=8
        )
        
        bot = Bot(token=TELEGRAM_TOKEN, request=req)
        alert_text = (
            f"[ALERTE] Violence détectée : {violence_type}\n"
            f"Confiance : {confidence:.2f}"
        )
        bot.send_message(chat_id=TELEGRAM_CHAT_ID, text=alert_text)
        print(" Message texte Telegram envoyé.")

        # === Vérifier la taille de la vidéo avant d’envoyer ===
        video_size_mb = os.path.getsize(video_path) / (1024 * 1024)
        print(f"[INFO] Taille de la vidéo : {video_size_mb:.2f} Mo")

        if video_size_mb > 49:
            print(" Vidéo trop grande pour Telegram (limite 50 Mo). Non envoyée.")
        else:
            with open(video_path, 'rb') as video_file:
                bot.send_video(
                    chat_id=TELEGRAM_CHAT_ID,
                    video=video_file,
                    caption=f"Vidéo d'alerte : {os.path.basename(video_path)}"
                )
            print(" Vidéo envoyée sur Telegram.")

    except TelegramError as te:
        print(f" Erreur Telegram : {te}")
    except Exception as e:
        print(f" Erreur send_alert : {e}")
