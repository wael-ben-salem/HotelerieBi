"""
Configuration spécialisée pour chaque domaine d'assistant IA
"""

# Configuration des domaines avec leurs spécificités
DOMAIN_CONFIGS = {
    "finance": {
        "name": "Assistant Finance",
        "description": "Expert en analyse financière et KPIs de rentabilité",
        "icon": "💰",
        "color": "#2E8B57",  # Vert pour l'argent
        "files": [
            "KPI-s-Finance.csv",
            "Reservation-Facts.csv", 
            "DIM-Payment-Method.csv"
        ],
        "specialized_analyses": [
            "analyse_revenue_trends",
            "analyze_payment_methods", 
            "calculate_kpis"
        ],
        "keywords": [
            "revenu", "revenus", "coût", "coûts", "prix", "paiement", "paiements",
            "budget", "rentabilité", "profit", "argent", "financier", "financière",
            "chiffre", "chiffres", "vente", "ventes", "tarif", "tarifs"
        ],
        "sample_questions": [
            "Quel est le revenu total de l'hôtel ?",
            "Quelle est la méthode de paiement la plus utilisée ?",
            "Quel est le taux d'annulation ?",
            "Analysez les tendances de revenus mensuels"
        ]
    },
    
    "marketing": {
        "name": "Assistant Marketing",
        "description": "Expert en acquisition client et stratégies marketing",
        "icon": "📈",
        "color": "#FF6B6B",  # Rouge pour le marketing
        "files": [
            "KPI-s-Marketing.csv",
            "DIM-Booking-Channel.csv",
            "DIM-Guest-Info.csv"
        ],
        "specialized_analyses": [
            "analyze_booking_channels",
            "analyze_guest_segmentation",
            "calculate_marketing_kpis"
        ],
        "keywords": [
            "réservation", "réservations", "canal", "canaux", "booking",
            "acquisition", "client", "clients", "promotion", "campagne",
            "marketing", "publicité", "communication", "segmentation"
        ],
        "sample_questions": [
            "Quel est le canal de réservation le plus efficace ?",
            "Quelle est la segmentation client par nationalité ?",
            "Comment améliorer l'acquisition client ?",
            "Quels sont les KPIs marketing principaux ?"
        ]
    },
    
    "operations": {
        "name": "Assistant Opérations",
        "description": "Expert en gestion opérationnelle et optimisation des ressources",
        "icon": "⚙️",
        "color": "#4ECDC4",  # Turquoise pour les opérations
        "files": [
            "KPI-s-Operations.csv",
            "DIM-Room-Type.csv",
            "DIM-Amenities-Used.csv"
        ],
        "specialized_analyses": [
            "analyze_room_occupancy",
            "analyze_amenities_usage",
            "calculate_operations_kpis"
        ],
        "keywords": [
            "chambre", "chambres", "occupation", "occupé", "libre",
            "équipement", "équipements", "amenities", "service", "services",
            "maintenance", "nettoyage", "réception", "opérationnel"
        ],
        "sample_questions": [
            "Quel est le type de chambre le plus occupé ?",
            "Quels sont les équipements les plus utilisés ?",
            "Comment optimiser l'occupation des chambres ?",
            "Quels sont les KPIs opérationnels principaux ?"
        ]
    },
    
    "relations_client": {
        "name": "Assistant Relations Client",
        "description": "Expert en satisfaction client et fidélisation",
        "icon": "👥",
        "color": "#9B59B6",  # Violet pour les relations client
        "files": [
            "KPI-s-Relations-Client.csv",
            "DIM-Guest-Info.csv",
            "DIM-Special-Requests.csv"
        ],
        "specialized_analyses": [
            "analyze_customer_satisfaction",
            "analyze_loyalty_program",
            "analyze_special_requests"
        ],
        "keywords": [
            "satisfaction", "fidélisation", "avis", "rating", "note",
            "service client", "demande", "demandes", "spécial", "spéciale",
            "personnalisation", "expérience", "client", "clients"
        ],
        "sample_questions": [
            "Quel est le niveau de satisfaction client ?",
            "Comment améliorer la fidélisation ?",
            "Quelles sont les demandes spéciales les plus fréquentes ?",
            "Quels sont les KPIs relations client principaux ?"
        ]
    },
    
    "direction": {
        "name": "Assistant Direction",
        "description": "Expert en stratégie et KPIs globaux",
        "icon": "🎯",
        "color": "#E74C3C",  # Rouge foncé pour la direction
        "files": [
            "KPI-s-Direction.csv",
            "Mesures.csv",
            "Reservation-Facts.csv"
        ],
        "specialized_analyses": [
            "analyze_global_performance",
            "analyze_strategic_trends",
            "calculate_strategic_kpis"
        ],
        "keywords": [
            "kpi", "kpis", "performance", "stratégie", "objectif", "objectifs",
            "tableau de bord", "rapport", "rapports", "direction", "général",
            "global", "globale", "vision", "mission", "plan", "plans"
        ],
        "sample_questions": [
            "Quelle est la performance globale de l'hôtel ?",
            "Quelles sont les tendances stratégiques ?",
            "Comment améliorer la rentabilité ?",
            "Quels sont les KPIs direction principaux ?"
        ]
    }
}

# Configuration des modèles LLM par domaine
LLM_CONFIGS = {
    "finance": {
        "model": "mistral:7b",
        "temperature": 0.3,  # Plus précis pour les analyses financières
        "max_tokens": 500,
        "system_prompt": "Tu es un expert financier spécialisé dans l'industrie hôtelière. Réponds avec des données précises et des recommandations chiffrées."
    },
    "marketing": {
        "model": "mistral:7b", 
        "temperature": 0.5,  # Plus créatif pour les stratégies marketing
        "max_tokens": 600,
        "system_prompt": "Tu es un expert marketing spécialisé dans l'industrie hôtelière. Propose des stratégies créatives et des recommandations d'acquisition."
    },
    "operations": {
        "model": "mistral:7b",
        "temperature": 0.4,  # Équilibré pour les opérations
        "max_tokens": 550,
        "system_prompt": "Tu es un expert opérationnel spécialisé dans l'industrie hôtelière. Propose des améliorations pratiques et mesurables."
    },
    "relations_client": {
        "model": "mistral:7b",
        "temperature": 0.6,  # Plus empathique pour les relations client
        "max_tokens": 600,
        "system_prompt": "Tu es un expert en relations client spécialisé dans l'industrie hôtelière. Mets l'accent sur l'expérience client et la satisfaction."
    },
    "direction": {
        "model": "mistral:7b",
        "temperature": 0.4,  # Équilibré pour la stratégie
        "max_tokens": 700,
        "system_prompt": "Tu es un directeur général spécialisé dans l'industrie hôtelière. Propose une vision globale et des recommandations stratégiques."
    }
}

# Configuration des vector stores par domaine
VECTOR_STORE_CONFIGS = {
    "finance": {
        "type": "faiss",
        "dimension": 384,
        "index_type": "IndexFlatIP",
        "persist_dir": "./vector_stores/finance"
    },
    "marketing": {
        "type": "faiss", 
        "dimension": 384,
        "index_type": "IndexFlatIP",
        "persist_dir": "./vector_stores/marketing"
    },
    "operations": {
        "type": "faiss",
        "dimension": 384,
        "index_type": "IndexFlatIP", 
        "persist_dir": "./vector_stores/operations"
    },
    "relations_client": {
        "type": "faiss",
        "dimension": 384,
        "index_type": "IndexFlatIP",
        "persist_dir": "./vector_stores/relations_client"
    },
    "direction": {
        "type": "faiss",
        "dimension": 384,
        "index_type": "IndexFlatIP",
        "persist_dir": "./vector_stores/direction"
    }
}

# Configuration des métriques par domaine
METRICS_CONFIGS = {
    "finance": {
        "primary_kpis": ["total_revenue", "avg_revenue_per_reservation", "cancellation_rate"],
        "secondary_kpis": ["revenue_by_channel", "payment_method_distribution"],
        "alerts": {
            "cancellation_rate": {"threshold": 20, "message": "Taux d'annulation élevé"},
            "avg_revenue": {"threshold": 1000, "message": "Revenu moyen faible"}
        }
    },
    "marketing": {
        "primary_kpis": ["total_reservations", "channels_count", "most_effective_channel"],
        "secondary_kpis": ["channel_conversion", "revenue_by_channel"],
        "alerts": {
            "channel_concentration": {"threshold": 80, "message": "Concentration excessive sur un canal"},
            "acquisition_cost": {"threshold": 100, "message": "Coût d'acquisition élevé"}
        }
    },
    "operations": {
        "primary_kpis": ["total_reservations", "room_types_count", "amenities_count"],
        "secondary_kpis": ["occupancy_by_type", "amenities_usage"],
        "alerts": {
            "occupancy_rate": {"threshold": 70, "message": "Taux d'occupation faible"},
            "maintenance_backlog": {"threshold": 10, "message": "Arriéré de maintenance"}
        }
    },
    "relations_client": {
        "primary_kpis": ["total_reservations", "loyalty_rate", "average_satisfaction"],
        "secondary_kpis": ["special_requests_count", "loyalty_distribution"],
        "alerts": {
            "satisfaction_score": {"threshold": 4.0, "message": "Score de satisfaction faible"},
            "loyalty_rate": {"threshold": 30, "message": "Taux de fidélisation faible"}
        }
    },
    "direction": {
        "primary_kpis": ["total_revenue", "total_reservations", "growth_rate"],
        "secondary_kpis": ["cancellation_rate", "revenue_growth"],
        "alerts": {
            "growth_rate": {"threshold": 5, "message": "Croissance faible"},
            "cancellation_rate": {"threshold": 15, "message": "Taux d'annulation élevé"}
        }
    }
}

# Configuration des rapports par domaine
REPORT_CONFIGS = {
    "finance": {
        "daily_report": ["revenue_summary", "payment_methods", "cancellation_rate"],
        "weekly_report": ["revenue_trends", "channel_performance", "financial_kpis"],
        "monthly_report": ["comprehensive_financial_analysis", "budget_vs_actual", "forecasting"]
    },
    "marketing": {
        "daily_report": ["channel_performance", "new_acquisitions", "campaign_results"],
        "weekly_report": ["guest_segmentation", "conversion_rates", "marketing_kpis"],
        "monthly_report": ["comprehensive_marketing_analysis", "roi_analysis", "strategy_recommendations"]
    },
    "operations": {
        "daily_report": ["occupancy_status", "room_availability", "maintenance_alerts"],
        "weekly_report": ["occupancy_trends", "amenities_usage", "operational_kpis"],
        "monthly_report": ["comprehensive_operations_analysis", "efficiency_metrics", "optimization_opportunities"]
    },
    "relations_client": {
        "daily_report": ["satisfaction_scores", "guest_feedback", "special_requests"],
        "weekly_report": ["loyalty_program_status", "guest_experience_metrics", "client_kpis"],
        "monthly_report": ["comprehensive_client_analysis", "retention_analysis", "experience_improvements"]
    },
    "direction": {
        "daily_report": ["global_kpis", "performance_summary", "strategic_alerts"],
        "weekly_report": ["strategic_trends", "cross_domain_analysis", "leadership_kpis"],
        "monthly_report": ["comprehensive_strategic_analysis", "business_performance", "strategic_recommendations"]
    }
}


