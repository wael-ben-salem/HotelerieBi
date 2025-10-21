#!/usr/bin/env python3
"""
Prompts et templates pour les assistants IA
"""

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

# Mots-clés pour la détection de domaine
DOMAIN_KEYWORDS = {
    "finance": [
        "revenu", "revenue", "coût", "cost", "budget", "rentabilité", "profit", "paiement", 
        "argent", "money", "financier", "financial", "chiffre", "affaires", "business",
        "vente", "sale", "prix", "price", "tarif", "rate", "facture", "invoice"
    ],
    "marketing": [
        "canal", "channel", "réservation", "booking", "client", "customer", "acquisition",
        "promotion", "marketing", "publicité", "advertising", "campagne", "campaign",
        "segmentation", "cible", "target", "marché", "market", "concurrence", "competition"
    ],
    "operations": [
        "chambre", "room", "occupation", "occupancy", "équipement", "equipment", "service",
        "maintenance", "opération", "operation", "gestion", "management", "planning",
        "ressources", "resources", "personnel", "staff", "équipe", "team", "processus"
    ],
    "relations_client": [
        "satisfaction", "satisfaction", "avis", "review", "fidélisation", "loyalty",
        "client", "customer", "service", "support", "aide", "help", "assistance",
        "réclamation", "complaint", "retour", "feedback", "expérience", "experience"
    ],
    "direction": [
        "kpi", "performance", "stratégie", "strategy", "global", "rapport", "report",
        "direction", "management", "gestion", "leadership", "objectif", "objective",
        "indicateur", "indicator", "métrique", "metric", "tableau", "dashboard"
    ]
}

# Prompt pour la détection de domaine
DOMAIN_DETECTION_PROMPT = """
Analysez la question suivante et déterminez le domaine le plus approprié parmi :
- finance : questions sur les revenus, coûts, budgets, rentabilité
- marketing : questions sur les canaux, réservations, clients, campagnes
- operations : questions sur les chambres, occupation, équipements, services
- relations_client : questions sur la satisfaction, avis, fidélisation
- direction : questions sur les KPIs, stratégie, performance globale

Question: {question}

Répondez uniquement par le nom du domaine (finance, marketing, operations, relations_client, ou direction).
"""

