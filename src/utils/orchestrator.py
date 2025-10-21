import sys
import os
from typing import Dict, List
from datetime import datetime

# Ajouter le chemin des assistants
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from assistants.finance_assistant import FinanceAssistant
from assistants.marketing_assistant import MarketingAssistant
from assistants.operations_assistant import OperationsAssistant
from assistants.relations_client_assistant import RelationsClientAssistant
from assistants.direction_assistant import DirectionAssistant

class HotelAIOrchestrator:
    def __init__(self, data_path: str = None):
        # Chemin par défaut des données
        if data_path is None:
            project_root = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
            self.data_path = os.path.join(project_root, "data")
        else:
            self.data_path = data_path
        
        self.assistants = {}
        self.initialize_assistants()
    
    def initialize_assistants(self):
        """Initialise tous les assistants spécialisés"""
        try:
            print(f"📁 Chargement des données depuis: {self.data_path}")
            
            self.assistants['finance'] = FinanceAssistant(self.data_path)
            self.assistants['marketing'] = MarketingAssistant(self.data_path)
            self.assistants['operations'] = OperationsAssistant(self.data_path)
            self.assistants['relations_client'] = RelationsClientAssistant(self.data_path)
            self.assistants['direction'] = DirectionAssistant(self.data_path)
            
            print("✅ Tous les assistants IA initialisés avec succès")
        except Exception as e:
            print(f"❌ Erreur initialisation assistants: {e}")
    
    def detect_domain(self, question: str) -> str:
        """Détecte automatiquement le domaine de la question"""
        question_lower = question.lower()
        
        domain_keywords = {
            'finance': ['revenu', 'profit', 'marge', 'coût', 'budget', 'financ', 'revpar', 'adr', 'euro', '€', 'chiffre'],
            'marketing': ['canal', 'channel', 'booking', 'marketing', 'campagne', 'acquisition', 'lead', 'annulation'],
            'operations': ['occupation', 'opération', 'réception', 'chambre', 'séjour', 'arrivée', 'départ', 'nuit'],
            'relations_client': ['client', 'satisfaction', 'fidélité', 'note', 'review', 'loyalty', 'service', 'évaluation'],
            'direction': ['stratégie', 'performance', 'global', 'synthèse', 'executif', 'direction', 'kpi global', 'vue']
        }
        
        scores = {domain: 0 for domain in domain_keywords.keys()}
        
        for domain, keywords in domain_keywords.items():
            for keyword in keywords:
                if keyword in question_lower:
                    scores[domain] += 1
        
        # Retourne le domaine avec le score le plus élevé
        best_domain = max(scores, key=scores.get)
        return best_domain if scores[best_domain] > 0 else 'direction'  # Par défaut: direction
    
    def route_question(self, question: str, forced_domain: str = None) -> Dict:
        """Route la question vers l'assistant approprié"""
        start_time = datetime.now()
        
        try:
            # Déterminer le domaine
            domain = forced_domain.lower() if forced_domain else self.detect_domain(question)
            
            if domain not in self.assistants:
                return {
                    "error": f"Domaine '{domain}' non supporté. Domaines disponibles: {list(self.assistants.keys())}",
                    "timestamp": datetime.now().isoformat()
                }
            
            # Vérifier que l'assistant a chargé les données
            assistant = self.assistants[domain]
            if not assistant.data_loaded:
                return {
                    "error": f"Assistant {domain} non disponible - données non chargées",
                    "timestamp": datetime.now().isoformat()
                }
            
            # Obtenir la réponse de l'assistant spécialisé
            result = assistant.analyze_question(question)
            
            # Calcul du temps de réponse
            response_time = (datetime.now() - start_time).total_seconds() * 1000
            
            # Enrichir avec des métadonnées
            result.update({
                "question": question,
                "detected_domain": domain,
                "domain_description": self.get_domain_description(domain),
                "timestamp": datetime.now().isoformat(),
                "response_time_ms": response_time,
                "assistant_used": f"{domain}_assistant"
            })
            
            return result
            
        except Exception as e:
            return {
                "error": f"Erreur lors du traitement: {str(e)}",
                "timestamp": datetime.now().isoformat(),
                "response_time_ms": (datetime.now() - start_time).total_seconds() * 1000
            }
    
    def get_domain_description(self, domain: str) -> str:
        """Retourne la description d'un domaine"""
        descriptions = {
            'finance': "Analyse financière, revenus, rentabilité et indicateurs économiques",
            'marketing': "Performance commerciale, canaux de réservation et analyse marketing",
            'operations': "Gestion opérationnelle, occupation et efficacité des services",
            'relations_client': "Satisfaction client, fidélisation et qualité de service",
            'direction': "Vue stratégique globale et indicateurs de performance executive"
        }
        return descriptions.get(domain, "Domaine non spécifié")
    
    def get_health_status(self) -> Dict:
        """Retourne l'état de santé de tous les assistants"""
        status = {}
        for domain, assistant in self.assistants.items():
            status[domain] = {
                "data_loaded": assistant.data_loaded,
                "data_quality": assistant.validate_data_quality(),
                "records_count": len(assistant.fact_reservation) if assistant.data_loaded else 0
            }
        
        available_assistants = [domain for domain, status in status.items() if status["data_loaded"]]
        
        return {
            "status": "healthy" if all(s["data_loaded"] for s in status.values()) else "degraded",
            "assistants_status": status,
            "total_assistants": len(self.assistants),
            "available_assistants": available_assistants,
            "data_path": self.data_path
        }
    
    def get_domain_summary(self, domain: str) -> Dict:
        """Récupère le résumé d'un domaine spécifique"""
        if domain not in self.assistants:
            return {"error": f"Domaine '{domain}' non trouvé"}
        
        assistant = self.assistants[domain]
        
        return {
            "summary": {
                "domain": domain,
                "data_loaded": assistant.data_loaded,
                "records_count": len(assistant.fact_reservation) if assistant.data_loaded else 0,
                "dashboard_description": assistant.describe_dashboard(),
                "data_quality": assistant.validate_data_quality()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_global_summary(self) -> Dict:
        """Récupère un résumé global de tous les domaines"""
        domain_summaries = {}
        total_records = 0
        
        for domain, assistant in self.assistants.items():
            if assistant.data_loaded:
                records_count = len(assistant.fact_reservation)
                domain_summaries[domain] = {
                    "records_count": records_count,
                    "data_quality": assistant.validate_data_quality()
                }
                total_records += records_count
        
        return {
            "global_summary": {
                "total_domains": len(self.assistants),
                "active_domains": len([d for d in domain_summaries.keys()]),
                "total_records": total_records,
                "domain_summaries": domain_summaries
            },
            "usage_stats": {
                "total_requests": 0,  # À implémenter avec un compteur
                "average_response_time": 0
            },
            "timestamp": datetime.now().isoformat()
        }