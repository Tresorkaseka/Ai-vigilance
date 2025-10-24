# AI Vigilance - Système de Surveillance Intelligente

AI Vigilance est un système de surveillance intelligente utilisant l'intelligence artificielle pour détecter les actes de violence dans des flux vidéos en temps réel.

## Fonctionnalités

- Détection de violence en temps réel dans les flux vidéos
- Interface graphique conviviale avec PyQt5
- Tableau de bord web pour la visualisation des incidents
- Système d'alerte multi-canaux (email et Telegram)
- Enregistrement automatique des vidéos d'incidents
- Base de données SQLite pour le stockage des événements
- Alarme sonore locale

## Technologies utilisées

- **Python** : Langage principal
- **TensorFlow/Keras** : Modèle d'IA pour la détection
- **OpenCV** : Traitement vidéo
- **Flask** : Serveur web du tableau de bord
- **PyQt5** : Interface graphique
- **SQLite** : Base de données
- **Pygame** : Gestion audio

## Installation

1. Clonez ce dépôt :
```bash
git clone https://github.com/Tresorkaseka/Ai-vigilance

2. Créez un environnement virtuel :
```bash
python -m venv venv
```

3. Activez l'environnement virtuel :
```bash
# Sur Windows
venv\Scripts\activate
# Sur macOS/Linux
source venv/bin/activate
```

4. Installez les dépendances :
```bash
pip install -r requirements.txt
```

## Configuration

1. Assurez-vous que le modèle d'IA (`models/final_modelssss.keras`) est présent dans le dossier models/
2. Configurez vos identifiants pour les services d'alerte dans `utils/alert_system.py` :
   - Adresse email et mot de passe pour les alertes par email
   - Token Telegram et ID de chat pour les alertes Telegram

## Utilisation

Lancez l'interface graphique principale :
```bash
python app/interface.py
```

L'interface propose :
- Un bouton "Lancer la détection" pour démarrer la surveillance
- Un bouton "Ouvrir le Dashboard" pour accéder au tableau de bord web
- Un bouton "Quitter" pour fermer l'application

## Structure du projet

```
ai-vigilance/
├── app/
│   ├── main.py           # Système de détection de violence
│   ├── interface.py      # Interface graphique PyQt5
│   ├── dashboard.py      # Serveur Flask du tableau de bord
│   ├── templates/        # Fichiers HTML/CSS du tableau de bord
│   └── static/           # Fichiers statiques (vidéos, etc.)
├── models/               # Modèles d'IA
├── utils/                # Utilitaires (base de données, alertes, etc.)
├── requirements.txt      # Dépendances Python
└── README.md             # Documentation du projet
```

## Réinitialisation de la base de données

Pour réinitialiser la base de données SQLite :
```bash
python init_db.py
```

## Avertissement

Ce système est conçu à des fins de démonstration et de recherche. Il ne doit pas être utilisé comme solution de sécurité principale sans validation supplémentaire.

