"""
Backend FastAPI adapté pour les 5 assistants IA spécialisés
API REST avec routage intelligent vers les assistants spécialisés
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List, Optional
import uvicorn
import logging
from datetime import datetime
from contextlib import asynccontextmanager
import os
import sys

# Ajouter le chemin racine du projet
project_root = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
sys.path.append(project_root)

from src.utils.orchestrator import HotelAIOrchestrator

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configuration de l'API
API_HOST = "0.0.0.0"
API_PORT = 8000

# Configuration des domaines
DOMAIN_CONFIGS = {
    "finance": {
        "name": "Finance",
        "description": "Analyse financière, revenus, rentabilité et indicateurs économiques",
        "icon": "💰",
        "color": "#FF6B6B",
        "files": ["Reservation-Facts.csv", "DIM-Date.csv", "DIM-Room-Type.csv", "KPI-s-Finance.csv"],
        "sample_questions": [
            "Quel est le revenu total du dernier mois?",
            "Quelle est la marge nette actuelle?",
            "Comparez le RevPAR avec l'année dernière"
        ]
    },
    "marketing": {
        "name": "Marketing",
        "description": "Performance commerciale, canaux de réservation et analyse marketing",
        "icon": "📈",
        "color": "#4ECDC4",
        "files": ["Reservation-Facts.csv", "DIM-Booking-Channel.csv", "KPI-s-Marketing.csv"],
        "sample_questions": [
            "Quel canal génère le plus de revenus?",
            "Quel est le taux d'annulation par canal?",
            "Analysez la performance des canaux directs"
        ]
    },
    "operations": {
        "name": "Opérations",
        "description": "Gestion opérationnelle, occupation et efficacité des services",
        "icon": "⚙️",
        "color": "#45B7D1",
        "files": ["Reservation-Facts.csv", "DIM-Room_Type.csv", "DIM-Date.csv", "KPI-s-Operations.csv"],
        "sample_questions": [
            "Quel est le taux d'occupation actuel?",
            "Combien d'arrivées aujourd'hui?",
            "Analysez la durée moyenne des séjours"
        ]
    },
    "relations_client": {
        "name": "Relations Client",
        "description": "Satisfaction client, fidélisation et qualité de service",
        "icon": "😊",
        "color": "#96CEB4",
        "files": ["Reservation-Facts.csv", "DIM-Guest_Info.csv", "KPI-s-Relations-Client.csv"],
        "sample_questions": [
            "Quelle est la note moyenne des clients?",
            "Combien de clients fidèles avons-nous?",
            "Analysez la satisfaction par type de chambre"
        ]
    },
    "direction": {
        "name": "Direction",
        "description": "Vue stratégique globale et indicateurs de performance executive",
        "icon": "🎯",
        "color": "#FECA57",
        "files": ["Tous les fichiers"],
        "sample_questions": [
            "Quelle est la performance globale?",
            "Analysez les tendances stratégiques",
            "Comparaison avec l'année dernière"
        ]
    }
}

# Initialisation de l'orchestrateur
orchestrator = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Gestionnaire de cycle de vie de l'application"""
    global orchestrator
    try:
        logger.info("Initialisation de l'orchestrateur multi-assistants...")
        
        # Définir le chemin des données
        data_path = os.path.join(project_root, "data")
        logger.info(f"Chemin des données: {data_path}")
        
        orchestrator = HotelAIOrchestrator(data_path)
        health_status = orchestrator.get_health_status()
        logger.info(f"✓ Orchestrateur initialisé: {health_status['status']}")
        logger.info(f"📊 Assistants disponibles: {health_status['available_assistants']}")
        
        yield
    except Exception as e:
        logger.error(f"❌ Erreur lors de l'initialisation: {e}")
        raise
    finally:
        logger.info("Arrêt de l'application...")

# Initialisation de l'application FastAPI
app = FastAPI(
    title="Hotel AI System - Multi-Assistants spécialisés",
    description="API pour 5 assistants IA spécialisés avec orchestrateur central - Finance, Marketing, Opérations, Relations Client, Direction",
    version="3.0.0",
    lifespan=lifespan
)

# Configuration CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En production, spécifiez les domaines autorisés
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modèles Pydantic pour les requêtes/réponses
class QuestionRequest(BaseModel):
    question: str
    domain: Optional[str] = None  # Optionnel : forcer un domaine spécifique

class QuestionResponse(BaseModel):
    question: str
    detected_domain: str
    response: str
    domain_description: str
    domain_config: Dict
    timestamp: datetime
    processing_time_ms: float
    assistant_used: str

class DomainInfo(BaseModel):
    domain: str
    name: str
    description: str
    icon: str
    color: str
    files: List[str]
    sample_questions: List[str]
    status: str

class DomainSummary(BaseModel):
    domain: str
    summary: Dict
    timestamp: datetime

class HealthResponse(BaseModel):
    status: str
    timestamp: datetime
    orchestrator_status: Dict
    assistants_available: List[str]
    total_assistants: int

@app.get("/", response_model=Dict[str, str])
async def root():
    """Point d'entrée principal"""
    return {
        "message": "Hotel AI System - Multi-Assistants spécialisés",
        "version": "3.0.0",
        "architecture": "5 assistants spécialisés + orchestrateur central",
        "domains": ["finance", "marketing", "operations", "relations_client", "direction"],
        "docs": "/docs",
        "health": "/health",
        "domains_info": "/domains"
    }
@app.get("/debug/marketing-data")
async def debug_marketing_data():
    """Endpoint pour debugger les données marketing"""
    if not orchestrator:
        return {"error": "Orchestrateur non initialisé"}
    
    marketing = orchestrator.assistants['marketing']
    
    debug_info = {
        "data_loaded": marketing.data_loaded,
        "fact_reservation_columns": list(marketing.fact_reservation.columns) if marketing.data_loaded else [],
        "booking_channel_columns": list(marketing.dim_booking_channel.columns) if marketing.data_loaded else [],
        "fact_reservation_sample": marketing.fact_reservation[['BookingChannelID', 'TotalAmount']].head(3).to_dict('records') if marketing.data_loaded and 'TotalAmount' in marketing.fact_reservation.columns else "TotalAmount non trouvé",
        "booking_channel_sample": marketing.dim_booking_channel.head(3).to_dict('records') if marketing.data_loaded else [],
        "revenue_by_channel_raw": marketing.fact_reservation.groupby('BookingChannelID')['TotalAmount'].sum().to_dict() if marketing.data_loaded and 'TotalAmount' in marketing.fact_reservation.columns else {}
    }
    
    return debug_info

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Vérification de l'état de l'API et des assistants"""
    if not orchestrator:
        raise HTTPException(status_code=503, detail="Orchestrateur non initialisé")
    
    health_status = orchestrator.get_health_status()
    
    return HealthResponse(
        status=health_status["status"],
        timestamp=datetime.now(),
        orchestrator_status=health_status,
        assistants_available=health_status["available_assistants"],
        total_assistants=health_status["total_assistants"]
    )

@app.get("/domains", response_model=List[DomainInfo])
async def get_domains():
    """Récupère la liste des domaines disponibles avec leurs configurations"""
    if not orchestrator:
        raise HTTPException(status_code=503, detail="Orchestrateur non initialisé")
    
    domains_info = []
    health_status = orchestrator.get_health_status()
    available_assistants = health_status["available_assistants"]
    
    for domain, config in DOMAIN_CONFIGS.items():
        domains_info.append(DomainInfo(
            domain=domain,
            name=config["name"],
            description=config["description"],
            icon=config["icon"],
            color=config["color"],
            files=config["files"],
            sample_questions=config["sample_questions"],
            status="available" if domain in available_assistants else "unavailable"
        ))
    
    return domains_info

@app.get("/domains/{domain}", response_model=DomainInfo)
async def get_domain_info(domain: str):
    """Récupère les informations d'un domaine spécifique"""
    if domain not in DOMAIN_CONFIGS:
        raise HTTPException(status_code=404, detail=f"Domaine '{domain}' non trouvé")
    
    config = DOMAIN_CONFIGS[domain]
    health_status = orchestrator.get_health_status() if orchestrator else {"available_assistants": []}
    available_assistants = health_status.get("available_assistants", [])
    
    return DomainInfo(
        domain=domain,
        name=config["name"],
        description=config["description"],
        icon=config["icon"],
        color=config["color"],
        files=config["files"],
        sample_questions=config["sample_questions"],
        status="available" if domain in available_assistants else "unavailable"
    )

@app.post("/ask", response_model=QuestionResponse)
async def ask_question(request: QuestionRequest):
    """
    Point d'entrée principal pour poser une question à l'assistant approprié
    
    L'orchestrateur détecte automatiquement le domaine et route vers l'assistant spécialisé
    """
    if not orchestrator:
        raise HTTPException(status_code=503, detail="Orchestrateur non initialisé")
    
    try:
        # Routage vers l'assistant spécialisé
        result = orchestrator.route_question(request.question, request.domain)
        
        if "error" in result:
            raise HTTPException(status_code=400, detail=result["error"])
        
        # Enrichissement avec la configuration du domaine
        domain_config = DOMAIN_CONFIGS.get(result["detected_domain"], {})
        
        return QuestionResponse(
            question=result["question"],
            detected_domain=result["detected_domain"],
            response=result["response"],
            domain_description=result["domain_description"],
            domain_config=domain_config,
            timestamp=datetime.fromisoformat(result["timestamp"]),
            processing_time_ms=result["response_time_ms"],
            assistant_used=result["assistant_used"]
        )
        
    except Exception as e:
        logger.error(f"Erreur lors du traitement de la question: {e}")
        raise HTTPException(status_code=500, detail=f"Erreur interne: {str(e)}")

@app.post("/ask/{domain}", response_model=QuestionResponse)
async def ask_domain_specific(domain: str, request: QuestionRequest):
    """
    Pose une question directement à un assistant de domaine spécifique
    """
    if not orchestrator:
        raise HTTPException(status_code=503, detail="Orchestrateur non initialisé")
    
    if domain not in DOMAIN_CONFIGS:
        raise HTTPException(
            status_code=400, 
            detail=f"Domaine '{domain}' non supporté. Domaines disponibles: {list(DOMAIN_CONFIGS.keys())}"
        )
    
    try:
        # Routage direct vers le domaine spécifié
        result = orchestrator.route_question(request.question, domain)
        
        if "error" in result:
            raise HTTPException(status_code=400, detail=result["error"])
        
        # Enrichissement avec la configuration du domaine
        domain_config = DOMAIN_CONFIGS.get(domain, {})
        
        return QuestionResponse(
            question=result["question"],
            detected_domain=result["detected_domain"],
            response=result["response"],
            domain_description=result["domain_description"],
            domain_config=domain_config,
            timestamp=datetime.fromisoformat(result["timestamp"]),
            processing_time_ms=result["response_time_ms"],
            assistant_used=result["assistant_used"]
        )
        
    except Exception as e:
        logger.error(f"Erreur lors du traitement de la question pour le domaine {domain}: {e}")
        raise HTTPException(status_code=500, detail=f"Erreur interne: {str(e)}")

@app.get("/domains/{domain}/summary", response_model=DomainSummary)
async def get_domain_summary(domain: str):
    """Récupère le résumé d'un domaine spécifique"""
    if not orchestrator:
        raise HTTPException(status_code=503, detail="Orchestrateur non initialisé")
    
    if domain not in DOMAIN_CONFIGS:
        raise HTTPException(status_code=404, detail=f"Domaine '{domain}' non trouvé")
    
    try:
        result = orchestrator.get_domain_summary(domain)
        
        if "error" in result:
            raise HTTPException(status_code=400, detail=result["error"])
        
        return DomainSummary(
            domain=domain,
            summary=result["summary"],
            timestamp=datetime.fromisoformat(result["timestamp"])
        )
        
    except Exception as e:
        logger.error(f"Erreur lors du résumé du domaine {domain}: {e}")
        raise HTTPException(status_code=500, detail=f"Erreur interne: {str(e)}")

@app.get("/global-summary")
async def get_global_summary():
    """Récupère un résumé global de tous les domaines"""
    if not orchestrator:
        raise HTTPException(status_code=503, detail="Orchestrateur non initialisé")
    
    try:
        return orchestrator.get_global_summary()
    except Exception as e:
        logger.error(f"Erreur lors du résumé global: {e}")
        raise HTTPException(status_code=500, detail=f"Erreur interne: {str(e)}")

@app.get("/stats")
async def get_stats():
    """Statistiques d'utilisation des assistants"""
    if not orchestrator:
        raise HTTPException(status_code=503, detail="Orchestrateur non initialisé")
    
    try:
        global_summary = orchestrator.get_global_summary()
        return {
            "usage_stats": global_summary["usage_stats"],
            "health_status": orchestrator.get_health_status(),
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Erreur lors de la récupération des statistiques: {e}")
        raise HTTPException(status_code=500, detail=f"Erreur interne: {str(e)}")

@app.get("/domains/{domain}/config")
async def get_domain_config(domain: str):
    """Récupère la configuration d'un domaine"""
    if domain not in DOMAIN_CONFIGS:
        raise HTTPException(status_code=404, detail=f"Domaine '{domain}' non trouvé")
    
    return {
        "domain": domain,
        "config": DOMAIN_CONFIGS[domain],
        "timestamp": datetime.now().isoformat()
    }

@app.get("/sample-questions")
async def get_sample_questions():
    """Récupère des questions d'exemple pour chaque domaine"""
    sample_questions = {}
    
    for domain, config in DOMAIN_CONFIGS.items():
        sample_questions[domain] = {
            "name": config["name"],
            "icon": config["icon"],
            "color": config["color"],
            "questions": config["sample_questions"]
        }
    
    return {
        "sample_questions": sample_questions,
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    uvicorn.run(
        "src.api.main_multi_assistants:app",
        host=API_HOST,
        port=API_PORT,
        reload=True,
        log_level="info"
    )