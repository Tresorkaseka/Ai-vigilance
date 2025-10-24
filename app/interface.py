import sys
import subprocess
import threading
from PyQt5.QtWidgets import (QApplication, QWidget, QPushButton, QVBoxLayout, QLabel, 
                             QHBoxLayout, QFrame, QStackedWidget, QMainWindow, QSizePolicy)
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl, Qt
from PyQt5.QtGui import QFont, QIcon, QPalette, QColor, QLinearGradient, QBrush
import os

# Palette de couleurs personnalisée
PRIMARY_COLOR = "#6EC1E4"
SECONDARY_COLOR = "#54595F"
TEXT_COLOR = "#7A7A7A"
BACKGROUND_COLOR = "#F0F8FF"
ACCENT_COLOR = "#5cb0d9"

class DashboardWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Tableau de bord")
        self.setGeometry(100, 100, 1200, 700)
        
        # Créer le navigateur intégré
        self.browser = QWebEngineView()
        self.browser.setUrl(QUrl("http://127.0.0.1:5000/"))
        
        # Créer une barre d'outils
        toolbar = QFrame()
        toolbar_layout = QHBoxLayout(toolbar)
        toolbar.setStyleSheet(f"""
            background-color: {PRIMARY_COLOR};
            padding: 2px;
            border-radius: 2px;
        """)
        
        # Bouton de retour
        self.btn_back = QPushButton("Retour")
        self.btn_back.setStyleSheet(f"""
            QPushButton {{
                background-color: white;
                color: {SECONDARY_COLOR};
                border: none;
                padding: 8px 16px;
                border-radius: 5px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: #f0f0f0;
            }}
        """)
        self.btn_back.clicked.connect(self.close)
        
        # Bouton d'actualisation
        self.btn_refresh = QPushButton("Actualiser")
        self.btn_refresh.setStyleSheet(f"""
            QPushButton {{
                background-color: white;
                color: {SECONDARY_COLOR};
                border: none;
                padding: 8px 16px;
                border-radius: 5px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: #f0f0f0;
            }}
        """)
        self.btn_refresh.clicked.connect(self.refresh)
        
        toolbar_layout.addWidget(self.btn_back)
        toolbar_layout.addStretch()
        toolbar_layout.addWidget(self.btn_refresh)
        
        # Layout principal
        main_layout = QVBoxLayout()
        main_layout.addWidget(toolbar)
        main_layout.addWidget(self.browser)
        
        # Widget central
        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)
        
        # Appliquer le style
        self.setStyleSheet(f"""
            QMainWindow {{
                background-color: {BACKGROUND_COLOR};
            }}
        """)
    
    def refresh(self):
        self.browser.reload()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AI vigilance")
        self.setGeometry(400, 200, 800, 500)
        
        # Créer le widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(30)
        
        # En-tête
        header = QFrame()
        header_layout = QVBoxLayout(header)
        header_layout.setAlignment(Qt.AlignCenter)
        
        title = QLabel("AI vigilance")
        title_font = QFont()
        title_font.setPointSize(28)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setStyleSheet(f"color: {SECONDARY_COLOR};")
        
        subtitle = QLabel("Système de vidéosurveillance intelligente")
        subtitle_font = QFont()
        subtitle_font.setPointSize(14)
        subtitle.setFont(subtitle_font)
        subtitle.setStyleSheet(f"color: {TEXT_COLOR}; margin-top: 10px;")
        
        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)
        
        # Section des boutons
        buttons_frame = QFrame()
        buttons_layout = QVBoxLayout(buttons_frame)
        buttons_layout.setSpacing(20)
        
        # Bouton de détection
        self.btn_detect = QPushButton("Lancer la détection")
        self.btn_detect.setMinimumHeight(60)
        self.btn_detect.setStyleSheet(f"""
            QPushButton {{
                background-color: {PRIMARY_COLOR};
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 18px;
                font-weight: bold;
                padding: 15px;
            }}
            QPushButton:hover {{
                background-color: {ACCENT_COLOR};
            }}
        """)
        
        # Bouton du tableau de bord
        self.btn_dashboard = QPushButton("Ouvrir le Dashboard")
        self.btn_dashboard.setMinimumHeight(60)
        self.btn_dashboard.setStyleSheet(f"""
            QPushButton {{
                background-color: {SECONDARY_COLOR};
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 18px;
                font-weight: bold;
                padding: 15px;
            }}
            QPushButton:hover {{
                background-color: #454a50;
            }}
        """)
        
        # Bouton de fermeture
        self.btn_quit = QPushButton("Quitter")
        self.btn_quit.setMinimumHeight(60)
        self.btn_quit.setStyleSheet(f"""
            QPushButton {{
                background-color: #dc3545;
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 18px;
                font-weight: bold;
                padding: 15px;
            }}
            QPushButton:hover {{
                background-color: #bd2130;
            }}
        """)
        
        # Ajouter les boutons au layout
        buttons_layout.addWidget(self.btn_detect)
        buttons_layout.addWidget(self.btn_dashboard)
        buttons_layout.addWidget(self.btn_quit)
        
        # Footer
        footer = QFrame()
        footer_layout = QVBoxLayout(footer)
        footer_layout.setAlignment(Qt.AlignCenter)
        
        version = QLabel("Version 1.0.0")
        version.setStyleSheet(f"color: {TEXT_COLOR};")
        
        copyright = QLabel("&copy; 2025 | AI vigilance")
        copyright.setStyleSheet(f"color: {TEXT_COLOR}; margin-top: 5px;")
        
        footer_layout.addWidget(version)
        footer_layout.addWidget(copyright)
        
        # Ajouter les éléments au layout principal
        main_layout.addWidget(header)
        main_layout.addWidget(buttons_frame, 1)
        main_layout.addWidget(footer)
        
        # Connecter les signaux
        self.btn_detect.clicked.connect(self.start_detection)
        self.btn_dashboard.clicked.connect(self.open_dashboard)
        self.btn_quit.clicked.connect(self.close)
        
        # Appliquer le style
        self.setStyleSheet(f"""
            QMainWindow {{
                background-color: {BACKGROUND_COLOR};
            }}
            QFrame {{
                background-color: white;
                border-radius: 15px;
                padding: 20px;
            }}
        """)
        
        # Démarrer Flask en arrière-plan
        threading.Thread(target=self.start_dashboard_server, daemon=True).start()

    def start_detection(self):
        subprocess.Popen([sys.executable, os.path.join("main.py")])
        self.btn_detect.setText("Détection en cours...")
        self.btn_detect.setEnabled(False)

    def start_dashboard_server(self):
        subprocess.Popen([sys.executable, os.path.join("dashboard.py")])

    def open_dashboard(self):
        self.dashboard_window = DashboardWindow()
        self.dashboard_window.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Appliquer une palette de couleurs globale
    palette = app.palette()
    palette.setColor(QPalette.Window, QColor(BACKGROUND_COLOR))
    palette.setColor(QPalette.WindowText, QColor(SECONDARY_COLOR))
    app.setPalette(palette)
    
    # Créer et afficher la fenêtre principale
    main_win = MainWindow()
    main_win.show()
    sys.exit(app.exec_())