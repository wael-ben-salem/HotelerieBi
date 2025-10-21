#!/usr/bin/env python3
"""
Configuration pour les assistants IA
"""

# Configuration LLM
LLM_MODEL = "llama3.1:8b"
OLLAMA_BASE_URL = "http://localhost:11434"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Configuration des chemins
DATA_DIR = "data"
VECTOR_STORES_DIR = "vector_stores"

# Configuration des domaines
DOMAINS = {
    "finance": "Finance",
    "marketing": "Marketing", 
    "operations": "Opérations",
    "relations_client": "Relations Client",
    "direction": "Direction"
}

# Configuration API
API_HOST = "0.0.0.0"
API_PORT = 8000

# Configuration des domaines pour l'API
DOMAIN_CONFIGS = {
    "finance": {
        "name": "Finance",
        "description": "Analyse financière et KPIs de rentabilité",
        "icon": "💰",
        "color": "#2E8B57",
        "files": ["KPI-s-Finance.csv", "Reservation-Facts.csv", "DIM-Payment-Method.csv"],
        "sample_questions": [
            "Quel est le revenu total de l'hôtel ?",
            "Quelle est la méthode de paiement la plus utilisée ?",
            "Quel est le taux d'annulation ?"
        ]
    },
    "marketing": {
        "name": "Marketing",
        "description": "Analyse des canaux de réservation et segments clients",
        "icon": "📈",
        "color": "#4169E1",
        "files": ["KPI-s-Marketing.csv", "DIM-Booking-Channel.csv", "DIM-Guest-Info.csv"],
        "sample_questions": [
            "Quel est le canal de réservation le plus efficace ?",
            "Quels sont nos segments clients ?",
            "Comment analyser les KPIs marketing ?"
        ]
    },
    "operations": {
        "name": "Opérations",
        "description": "Gestion des chambres et opérations hôtelières",
        "icon": "⚙️",
        "color": "#FF6347",
        "files": ["DIM-Room-Type.csv", "DIM-Room.csv", "Reservation-Facts.csv"],
        "sample_questions": [
            "Quel est le taux d'occupation des chambres ?",
            "Quels sont les types de chambres disponibles ?",
            "Analysez les patterns des invités"
        ]
    },
    "relations_client": {
        "name": "Relations Client",
        "description": "Satisfaction client et fidélisation",
        "icon": "👥",
        "color": "#9370DB",
        "files": ["DIM-Guest.csv", "Reservation-Facts.csv", "DIM-Payment-Method.csv"],
        "sample_questions": [
            "Comment améliorer la satisfaction client ?",
            "Analysez le comportement des clients",
            "Quel est le taux de fidélisation ?"
        ]
    },
    "direction": {
        "name": "Direction",
        "description": "KPIs globaux et stratégie",
        "icon": "🎯",
        "color": "#DC143C",
        "files": ["Reservation-Facts.csv", "DIM-Guest.csv", "DIM-Room-Type.csv"],
        "sample_questions": [
            "Quels sont nos KPIs principaux ?",
            "Analysez les tendances de performance",
            "Quels sont les insights stratégiques ?"
        ]
    }
}

# Prompts par domaine
DOMAIN_PROMPTS = {
    "finance": """
    Vous êtes un assistant IA spécialisé en finance hôtelière.
    Analysez les données financières et fournissez des insights précis.
    """,
    "marketing": """
    Vous êtes un assistant IA spécialisé en marketing hôtelier.
    Analysez les données marketing et les canaux de réservation.
    """,
    "operations": """
    Vous êtes un assistant IA spécialisé en opérations hôtelières.
    Analysez les données opérationnelles et la gestion des chambres.
    """,
    "relations_client": """
    Vous êtes un assistant IA spécialisé en relations client hôtelières.
    Analysez la satisfaction client et les demandes spéciales.
    """,
    "direction": """
    Vous êtes un assistant IA spécialisé en direction hôtelière.
    Analysez les KPIs globaux et la stratégie.
    """
}

# Templates de réponse
RESPONSE_TEMPLATES = {
    "finance": "💰 **Analyse Financière**\n\n{response}",
    "marketing": "📈 **Analyse Marketing**\n\n{response}",
    "operations": "⚙️ **Analyse Opérationnelle**\n\n{response}",
    "relations_client": "👥 **Analyse Relations Client**\n\n{response}",
    "direction": "🎯 **Analyse Directionnelle**\n\n{response}"
}

