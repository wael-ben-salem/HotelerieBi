#!/usr/bin/env python3
"""
Configuration principale du système IA Hôtelier
"""

import os
from pathlib import Path

# Chemins de base
BASE_DIR = Path(__file__).parent.parent.parent
SRC_DIR = BASE_DIR / "src"
DATA_DIR = BASE_DIR / "data"
RESOURCES_DIR = BASE_DIR / "src" / "resources"

# Configuration API
API_CONFIG = {
    "host": "0.0.0.0",
    "port": 8000,
    "base_url": "http://localhost:8000",
    "timeout": 30
}

# Configuration Streamlit
STREAMLIT_CONFIG = {
    "host": "0.0.0.0",
    "port": 8501,
    "base_url": "http://localhost:8501"
}

# Configuration Ngrok
NGROK_CONFIG = {
    "port": 8501,
    "protocol": "http"
}

# Configuration des utilisateurs
USERS = {
    "admin": {"password": "admin123", "role": "admin", "name": "Administrateur"},
    "finance": {"password": "finance123", "role": "finance", "name": "Responsable Finance"},
    "marketing": {"password": "marketing123", "role": "marketing", "name": "Responsable Marketing"},
    "operations": {"password": "operations123", "role": "operations", "name": "Responsable Opérations"},
    "relations_client": {"password": "client123", "role": "relations_client", "name": "Responsable Relations Client"},
    "direction": {"password": "direction123", "role": "direction", "name": "Direction"}
}

# Configuration des domaines
DOMAINS = {
    "finance": {"name": "Finance", "icon": "💰", "color": "#2E8B57"},
    "marketing": {"name": "Marketing", "icon": "📈", "color": "#4169E1"},
    "operations": {"name": "Opérations", "icon": "⚙️", "color": "#FF6347"},
    "relations_client": {"name": "Relations Client", "icon": "👥", "color": "#9370DB"},
    "direction": {"name": "Direction", "icon": "🎯", "color": "#FFD700"}
}

# Configuration des fichiers de données
DATA_FILES = {
    "finance": [
        "KPI-s-Finance.csv",
        "Reservation-Facts.csv",
        "DIM-Payment-Method.csv"
    ],
    "marketing": [
        "KPI-s-Marketing.csv",
        "DIM-Booking-Channel.csv",
        "DIM-Guest-Info.csv"
    ],
    "operations": [
        "KPI-s-Operations.csv",
        "DIM-Room-Type.csv",
        "DIM-Amenities-Used.csv"
    ],
    "relations_client": [
        "KPI-s-Relations-Client.csv",
        "DIM-Guest-Info.csv",
        "DIM-Special-Requests.csv"
    ],
    "direction": [
        "KPI-s-Direction.csv",
        "Mesures.csv",
        "Reservation-Facts.csv"
    ]
}

# Configuration des ressources
RESOURCE_FILES = {
    "logo": "logo.png",
    "background": "arriereplan.png",
    "presentation": "Brown and White Minimalist Hotel Presentation.pptx"
}

def get_data_path(filename):
    """Retourne le chemin complet d'un fichier de données"""
    return DATA_DIR / filename

def get_resource_path(filename):
    """Retourne le chemin complet d'un fichier de ressource"""
    return RESOURCES_DIR / filename

def ensure_directories():
    """Crée les répertoires nécessaires s'ils n'existent pas"""
    directories = [DATA_DIR, RESOURCES_DIR]
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)




