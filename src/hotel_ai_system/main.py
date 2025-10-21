from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, JSONResponse, FileResponse
from pydantic import BaseModel
import requests
import uuid
from datetime import datetime
from typing import Dict, Optional
import os

# Configuration - PORT DIFFÉRENT
FRONTEND_PORT = 8001
BACKEND_URL = "http://localhost:8000"  # Votre backend existant

app = FastAPI(title="Hotel AI System Frontend", version="3.0")

# Configuration des dossiers
# Configuration des dossiers
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # Dossier hotel_ai_system
app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))


# Utilisateurs par domaine (garder pour l'authentification frontend)
USERS = {
    "admin": {"password": "admin123", "role": "admin", "name": "Administrateur"},
    "finance": {"password": "finance123", "role": "finance", "name": "Responsable Finance"},
    "marketing": {"password": "marketing123", "role": "marketing", "name": "Responsable Marketing"},
    "operations": {"password": "operations123", "role": "operations", "name": "Responsable Opérations"},
    "relations_client": {"password": "client123", "role": "relations_client", "name": "Responsable Relations Client"},
    "direction": {"password": "direction123", "role": "direction", "name": "Direction"}
}

# Configuration des domaines (synchronisée avec votre backend)
DOMAINS = {
    "finance": {"name": "Finance", "icon": "💰", "color": "#FF6B6B", "powerbi_url": "https://app.powerbi.com/reportEmbed?reportId=finance_report_id"},
    "marketing": {"name": "Marketing", "icon": "📈", "color": "#4ECDC4", "powerbi_url": "https://app.powerbi.com/reportEmbed?reportId=marketing_report_id"},
    "operations": {"name": "Opérations", "icon": "⚙️", "color": "#45B7D1", "powerbi_url": "https://app.powerbi.com/reportEmbed?reportId=operations_report_id"},
    "relations_client": {"name": "Relations Client", "icon": "👥", "color": "#96CEB4", "powerbi_url": "https://app.powerbi.com/reportEmbed?reportId=client_report_id"},
    "direction": {"name": "Direction", "icon": "🎯", "color": "#FECA57", "powerbi_url": "https://app.powerbi.com/reportEmbed?reportId=direction_report_id"}
}

# Stockage de session (en production, utiliser Redis ou database)
sessions = {}

class LoginRequest(BaseModel):
    username: str
    password: str

class ChatRequest(BaseModel):
    message: str
    domain: str
    session_id: str

async def call_backend_api(endpoint: str, data: dict = None, method: str = "GET"):
    """Fonction utilitaire pour appeler votre backend existant"""
    try:
        url = f"{BACKEND_URL}{endpoint}"
        
        if method == "GET":
            response = requests.get(url, timeout=30)
        elif method == "POST":
            response = requests.post(url, json=data, timeout=30)
        else:
            raise ValueError(f"Méthode non supportée: {method}")
        
        response.raise_for_status()
        return response.json()
    
    except requests.exceptions.RequestException as e:
        print(f"Erreur de connexion au backend {url}: {e}")
        raise HTTPException(status_code=500, detail=f"Erreur de connexion au backend: {str(e)}")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html",  {
            "request": request,
            "page": "home",
            "user": None,
            "domain_names": {},        # <-- ajouté
            "accessible_domains": [],  # <-- ajouté
            "domains": {},             # <-- si utilisé dans template
        }
    )

@app.post("/api/login")
async def login(login_data: LoginRequest):
    if login_data.username in USERS and USERS[login_data.username]["password"] == login_data.password:
        session_id = str(uuid.uuid4())
        user_role = USERS[login_data.username]["role"]
        user_name = USERS[login_data.username]["name"]
        
        sessions[session_id] = {
            "username": login_data.username,
            "role": user_role,
            "name": user_name
        }
        return {
            "success": True,
            "session_id": session_id,
            "user": sessions[session_id]
        }
    else:
        return {"success": False, "error": "Identifiants incorrects"}

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request, session_id: str = None):
    if not session_id or session_id not in sessions:
        return templates.TemplateResponse("index.html", {"request": request, "page": "home"})
    
    user_data = sessions[session_id]
    
    # Déterminer les domaines accessibles selon le rôle
    if user_data["role"] == "admin":
        accessible_domains = list(DOMAINS.keys())
    else:
        accessible_domains = [user_data["role"]]
    
    # Noms des domaines pour l'affichage
    domain_names = {
        'admin': 'Administrateur',
        'finance': 'Finance', 
        'marketing': 'Marketing',
        'operations': 'Opérations',
        'relations_client': 'Relations Client',
        'direction': 'Direction',
        'prediction' : 'Prediction'
    }
    
    return templates.TemplateResponse("index.html", {
        "request": request, 
        "page": "dashboard",
        "user": user_data,
        "domains": DOMAINS,
        "accessible_domains": accessible_domains,
        "domain_names": domain_names,
        "session_id": session_id
    })

@app.post("/api/chat")
async def chat(chat_data: ChatRequest):
    if chat_data.session_id not in sessions:
        return {"success": False, "error": "Session invalide"}
    
    # Utiliser VOTRE BACKEND EXISTANT pour les réponses IA
    try:
        response = await call_backend_api(
            "/ask", 
            {
                "question": chat_data.message,
                "domain": chat_data.domain
            }, 
            "POST"
        )
        
        return {
            "success": True, 
            "response": response.get("response", "Réponse non disponible")
        }
    
    except HTTPException as e:
        print(f"Erreur backend IA: {e}")
        # Fallback si le backend IA n'est pas disponible
        domain_info = DOMAINS.get(chat_data.domain, {"name": chat_data.domain})
        fallback_response = f"""
🔍 **Analyse du domaine {domain_info['name']}**

**Question :** {chat_data.message}

💡 **Réponse IA :** Je traite votre demande avec les données réelles du système {domain_info['name']}. 

📊 **Recommandations :**
- Consultez le dashboard pour des insights détaillés
- Analysez les KPIs récents
- Contactez l'équipe pour des données spécifiques

🔄 *Backend IA temporairement indisponible.*
        """
        
        return {"success": True, "response": fallback_response}

@app.get("/api/logout")
async def logout(session_id: str):
    if session_id in sessions:
        del sessions[session_id]
    return {"success": True}

@app.get("/presentation")
async def get_presentation():
    """Endpoint pour servir le fichier de présentation PDF"""
    presentation_path = "static/images/Brown and White Minimalist Hotel Presentation.pdf"
    if os.path.exists(presentation_path):
        return FileResponse(
            presentation_path,
            media_type='application/pdf',
            filename="Presentation_Hotel_AI_System.pdf"
        )
    else:
        raise HTTPException(status_code=404, detail="Fichier de présentation non trouvé")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app, 
        host="0.0.0.0", 
        port=FRONTEND_PORT,
        reload=True
    )