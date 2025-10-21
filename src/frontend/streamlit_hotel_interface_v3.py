#!/usr/bin/env python3
"""
Interface Streamlit V3.0 - Système Multi-Assistants Hôtelier
Page d'accueil avec animations, login et dashboards par domaine
"""

import streamlit as st
import requests
import json
import os
import sys
from pathlib import Path
import base64
from typing import Dict, List, Optional

# Configuration de la page
st.set_page_config(
    page_title="Hotel AI System V3.0",
    page_icon="🏨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Configuration API
API_BASE_URL = "http://localhost:8000"

# Utilisateurs par domaine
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
    "finance": {"name": "Finance", "icon": "💰", "color": "#FF6B6B"},
    "marketing": {"name": "Marketing", "icon": "📈", "color": "#4ECDC4"},
    "operations": {"name": "Opérations", "icon": "⚙️", "color": "#45B7D1"},
    "relations_client": {"name": "Relations Client", "icon": "👥", "color": "#96CEB4"},
    "direction": {"name": "Direction", "icon": "🎯", "color": "#FECA57"}
}

# URLs PowerBI par domaine
POWERBI_URLS = {
    "finance": "https://app.powerbi.com/reportEmbed?reportId=finance_report_id",
    "marketing": "https://app.powerbi.com/reportEmbed?reportId=marketing_report_id", 
    "operations": "https://app.powerbi.com/reportEmbed?reportId=operations_report_id",
    "relations_client": "https://app.powerbi.com/reportEmbed?reportId=client_report_id",
    "direction": "https://app.powerbi.com/reportEmbed?reportId=direction_report_id"
}

def get_powerbi_url(domain: str) -> str:
    """Retourne l'URL PowerBI pour le domaine donné"""
    return POWERBI_URLS.get(domain, "https://app.powerbi.com")

def get_powerbi_description(domain: str) -> str:
    """Retourne la description du dashboard PowerBI"""
    descriptions = {
        "finance": "Dashboard Financier - Analyse des revenus et dépenses",
        "marketing": "Dashboard Marketing - Performance des campagnes",
        "operations": "Dashboard Opérations - Gestion des chambres et services",
        "relations_client": "Dashboard Relations Client - Satisfaction et fidélisation", 
        "direction": "Dashboard Direction - Vue d'ensemble de l'hôtel"
    }
    return descriptions.get(domain, "Dashboard")

def load_image_as_base64(image_path: str) -> str:
    """Charge une image et la convertit en base64"""
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except FileNotFoundError:
        return None

def get_image_base64(image_path: str) -> str:
    """Récupère l'image en base64 ou retourne None si non trouvée"""
    try:
        return load_image_as_base64(image_path)
    except:
        return None

def create_welcome_page():
    """Crée la page d'accueil avec animations"""
    
    # Charger les images
    logo_base64 = get_image_base64(r"C:\Users\waelg\OneDrive\Bureau\4DS\BI\dataset\src\resources\logo.png")
    background_base64 = get_image_base64(r"C:\Users\waelg\OneDrive\Bureau\4DS\BI\dataset\src\resources\arriereplan.png")
    
    # CSS pour les animations et le style
    st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    .main-container {{
        font-family: 'Poppins', sans-serif;
        min-height: 100vh;
        margin: 0;
        padding: 0;
        {"background: url('data:image/png;base64,{background_base64}') no-repeat center center fixed;" if background_base64 else "background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);"}
        background-size: cover;
    }}
    
    .welcome-container {{
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        min-height: 100vh;
        padding: 2rem;
        position: relative;
        overflow: hidden;
        background: {"rgba(0,0,0,0.4)" if background_base64 else "transparent"};
    }}
    
    .logo-container {{
        text-align: center;
        margin-bottom: 3rem;
        z-index: 10;
        animation: fadeInUp 1s ease-out;
    }}
    
    .logo {{
        max-width: 200px;
        height: auto;
        border-radius: 20px;
        box-shadow: 0 20px 40px rgba(0,0,0,0.1);
        animation: pulse 2s ease-in-out infinite;
    }}
    
    @keyframes pulse {{
        0%, 100% {{ transform: scale(1); }}
        50% {{ transform: scale(1.05); }}
    }}
    
    @keyframes fadeInUp {{
        from {{
            opacity: 0;
            transform: translateY(30px);
        }}
        to {{
            opacity: 1;
            transform: translateY(0);
        }}
    }}
    
    .welcome-title {{
        font-size: 3.5rem;
        font-weight: 700;
        color: white;
        margin: 1rem 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        animation: fadeInUp 1s ease-out 0.3s both;
    }}
    
    .welcome-subtitle {{
        font-size: 1.5rem;
        color: rgba(255,255,255,0.9);
        margin-bottom: 3rem;
        text-align: center;
        animation: fadeInUp 1s ease-out 0.6s both;
    }}
    
    .navbar {{
        display: flex;
        gap: 2rem;
        z-index: 10;
        animation: fadeInUp 1s ease-out 0.9s both;
        margin-bottom: 3rem;
        justify-content: center;
    }}
    
    .nav-button {{
        background: rgba(255,255,255,0.2);
        border: 2px solid rgba(255,255,255,0.3);
        color: white;
        padding: 1rem 2rem;
        border-radius: 50px;
        font-size: 1.1rem;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        backdrop-filter: blur(10px);
        text-decoration: none;
    }}
    
    .nav-button:hover {{
        background: rgba(255,255,255,0.3);
        border-color: rgba(255,255,255,0.5);
        transform: translateY(-2px);
        box-shadow: 0 10px 20px rgba(0,0,0,0.2);
    }}
    
    .features-grid {{
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 2rem;
        margin-top: 4rem;
        z-index: 10;
        animation: fadeInUp 1s ease-out 1.2s both;
    }}
    
    .feature-card {{
        background: rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.2);
        transition: transform 0.3s ease;
    }}
    
    .feature-card:hover {{
        transform: translateY(-5px);
    }}
    
    .feature-icon {{
        font-size: 3rem;
        margin-bottom: 1rem;
    }}
    
    .feature-title {{
        font-size: 1.3rem;
        font-weight: 600;
        color: white;
        margin-bottom: 0.5rem;
    }}
    
    .feature-description {{
        color: rgba(255,255,255,0.8);
        font-size: 0.9rem;
    }}
    
    /* Cacher les éléments Streamlit par défaut */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}
    .stApp {{background: transparent;}}
    </style>
    """, unsafe_allow_html=True)
    
    # Contenu de la page d'accueil
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    st.markdown('<div class="welcome-container">', unsafe_allow_html=True)
    
    # Logo
    if logo_base64:
        st.markdown(f'''
        <div class="logo-container">
            <img src="data:image/png;base64,{logo_base64}" alt="Hotel Logo" class="logo">
        </div>
        ''', unsafe_allow_html=True)
    else:
        st.markdown('''
        <div class="logo-container">
            <div style="width: 200px; height: 200px; background: rgba(255,255,255,0.2); border-radius: 20px; display: flex; align-items: center; justify-content: center; font-size: 4rem;">🏨</div>
        </div>
        ''', unsafe_allow_html=True)
    
    # Titre et sous-titre
    st.markdown('''
    <div class="welcome-title">Hotel AI System</div>
    <div class="welcome-subtitle">Intelligence Artificielle Multi-Domaines pour l'Hôtellerie</div>
    ''', unsafe_allow_html=True)
    
    # Navbar avec menu
    st.markdown('<div class="navbar">', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔐 Login", key="login_btn", use_container_width=True):
            st.session_state.page = "login"
            st.rerun()
    
    with col2:
        if st.button("📊 Présentation", key="presentation_btn", use_container_width=True):
            st.session_state.show_presentation = True
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Grille des fonctionnalités
    st.markdown('''
    <div class="features-grid">
        <div class="feature-card">
            <div class="feature-icon">💰</div>
            <div class="feature-title">Finance</div>
            <div class="feature-description">Analyse financière et KPIs de revenus</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">📈</div>
            <div class="feature-title">Marketing</div>
            <div class="feature-description">Stratégies marketing et acquisition client</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">⚙️</div>
            <div class="feature-title">Opérations</div>
            <div class="feature-description">Gestion des chambres et équipements</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">👥</div>
            <div class="feature-title">Relations Client</div>
            <div class="feature-description">Satisfaction et fidélisation client</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">🎯</div>
            <div class="feature-title">Direction</div>
            <div class="feature-description">KPIs globaux et stratégie d'entreprise</div>
        </div>
    </div>
    ''', unsafe_allow_html=True)
    
    st.markdown('</div></div>', unsafe_allow_html=True)

def create_presentation_popup():
    """Crée le popup pour afficher la présentation PowerPoint"""
    
    # CSS pour le popup
    st.markdown("""
    <style>
    .popup-overlay {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0,0,0,0.8);
        z-index: 9999;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    
    .popup-content {
        background: white;
        border-radius: 20px;
        padding: 2rem;
        max-width: 800px;
        max-height: 80vh;
        overflow-y: auto;
        position: relative;
        box-shadow: 0 20px 40px rgba(0,0,0,0.3);
    }
    
    .popup-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1.5rem;
        border-bottom: 2px solid #f0f0f0;
        padding-bottom: 1rem;
    }
    
    .popup-title {
        font-size: 1.8rem;
        font-weight: 700;
        color: #333;
        margin: 0;
    }
    
    .close-button {
        background: #ff4757;
        color: white;
        border: none;
        border-radius: 50%;
        width: 40px;
        height: 40px;
        font-size: 1.2rem;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    
    .close-button:hover {
        background: #ff3742;
    }
    
    .presentation-info {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1.5rem;
    }
    
    .file-path {
        background: #e9ecef;
        padding: 0.5rem 1rem;
        border-radius: 5px;
        font-family: monospace;
        margin: 0.5rem 0;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Contenu du popup
    st.markdown("""
    <div class="popup-overlay">
        <div class="popup-content">
            <div class="popup-header">
                <h2 class="popup-title">📊 Présentation Hôtel</h2>
            </div>
            <div class="presentation-info">
                <h4>Fichier PowerPoint disponible :</h4>
                <p><strong>Brown and White Minimalist Hotel Presentation.pptx</strong></p>
                <div class="file-path">
                    C:\\Users\\waelg\\OneDrive\\Bureau\\4DS\\BI\\dataset\\src\\resources\\Brown and White Minimalist Hotel Presentation.pptx
                </div>
                <p style="color: #28a745; margin-top: 1rem;">✅ Le fichier de présentation est disponible dans le répertoire spécifié.</p>
            </div>
            <div style="margin-top: 2rem;">
                <p><strong>Pour visualiser la présentation :</strong></p>
                <ol>
                    <li>Ouvrez l'explorateur de fichiers Windows</li>
                    <li>Naviguez vers le chemin ci-dessus</li>
                    <li>Double-cliquez sur le fichier PowerPoint pour l'ouvrir</li>
                </ol>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Bouton pour fermer le popup - placé en dehors du HTML pour fonctionner correctement
    col1, col2, col3 = st.columns([2, 1, 2])
    with col2:
        if st.button("Fermer la Présentation", key="close_presentation", use_container_width=True):
            st.session_state.show_presentation = False
            st.rerun()

def create_login_page():
    """Crée la page de login"""
    
    # Charger l'image de fond
    background_base64 = get_image_base64(r"C:\Users\waelg\OneDrive\Bureau\4DS\BI\dataset\src\resources\arriereplan.png")
    logo_base64 = get_image_base64(r"C:\Users\waelg\OneDrive\Bureau\4DS\BI\dataset\src\resources\logo.png")
    
    st.markdown(f"""
    <style>
    .login-container {{
        display: flex;
        align-items: center;
        justify-content: center;
        min-height: 100vh;
        {"background: url('data:image/png;base64,{background_base64}') no-repeat center center fixed;" if background_base64 else "background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);"}
        background-size: cover;
        padding: 2rem;
    }}
    
    .login-card {{
        background: rgba(255,255,255,0.95);
        border-radius: 20px;
        padding: 3rem;
        box-shadow: 0 20px 40px rgba(0,0,0,0.2);
        width: 100%;
        max-width: 450px;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.3);
    }}
    
    .login-logo {{
        text-align: center;
        margin-bottom: 2rem;
    }}
    
    .login-logo img {{
        max-width: 120px;
        border-radius: 15px;
    }}
    
    .login-title {{
        text-align: center;
        font-size: 2rem;
        font-weight: 700;
        color: #333;
        margin-bottom: 2rem;
    }}
    
    .stApp {{
        background: transparent;
    }}
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="login-container">', unsafe_allow_html=True)
    st.markdown('<div class="login-card">', unsafe_allow_html=True)
    
    # Logo
    if logo_base64:
        st.markdown(f'''
        <div class="login-logo">
            <img src="data:image/png;base64,{logo_base64}" alt="Hotel Logo">
        </div>
        ''', unsafe_allow_html=True)
    
    # Bouton retour
    if st.button("← Retour à l'accueil", key="back_to_welcome"):
        st.session_state.page = "welcome"
        st.rerun()
    
    st.markdown('<h1 class="login-title">🔐 Connexion</h1>', unsafe_allow_html=True)
    
    # Formulaire de login
    with st.form("login_form"):
        username = st.text_input("**Nom d'utilisateur**", placeholder="Entrez votre nom d'utilisateur")
        password = st.text_input("**Mot de passe**", type="password", placeholder="Entrez votre mot de passe")
        
        submitted = st.form_submit_button("**Se connecter**", use_container_width=True)
        
        if submitted:
            if username in USERS and USERS[username]["password"] == password:
                st.session_state.authenticated = True
                st.session_state.user = username
                st.session_state.user_role = USERS[username]["role"]
                st.session_state.user_name = USERS[username]["name"]
                st.session_state.page = "dashboard"
                st.success(f"✅ Connexion réussie ! Bienvenue {USERS[username]['name']}")
                st.rerun()
            else:
                st.error("❌ Nom d'utilisateur ou mot de passe incorrect")
    
    # Informations de connexion
    st.markdown("---")
    st.markdown("### 🔑 Comptes de test disponibles :")
    for user, info in USERS.items():
        st.markdown(f"**{info['name']}** : `{user}` / `{info['password']}`")
    
    st.markdown('</div></div>', unsafe_allow_html=True)

def create_ai_assistant_popup(domain: str):
    """Crée le popup de l'assistant IA"""
    
    # CSS pour le popup IA
    st.markdown("""
    <style>
    .ai-popup-overlay {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0,0,0,0.8);
        z-index: 9999;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    
    .ai-popup-content {
        background: white;
        border-radius: 20px;
        width: 90%;
        max-width: 800px;
        height: 80vh;
        display: flex;
        flex-direction: column;
        box-shadow: 0 20px 40px rgba(0,0,0,0.3);
    }
    
    .ai-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 20px 20px 0 0;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }
    
    .ai-title {
        font-size: 1.5rem;
        font-weight: 600;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .ai-chat-container {
        flex: 1;
        padding: 1.5rem;
        overflow-y: auto;
        background: #f8f9fa;
        display: flex;
        flex-direction: column;
        gap: 1rem;
    }
    
    .message {
        padding: 1rem;
        border-radius: 15px;
        max-width: 80%;
        word-wrap: break-word;
    }
    
    .user-message {
        background: #007bff;
        color: white;
        margin-left: auto;
        border-bottom-right-radius: 5px;
    }
    
    .ai-message {
        background: white;
        color: #333;
        border: 1px solid #dee2e6;
        border-bottom-left-radius: 5px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .ai-input-container {
        padding: 1.5rem;
        border-top: 1px solid #dee2e6;
        background: white;
        border-radius: 0 0 20px 20px;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header du popup
    domain_info = DOMAINS.get(domain, {"name": domain.title(), "icon": "🤖"})
    
    st.markdown(f'''
    <div class="ai-popup-overlay">
        <div class="ai-popup-content">
            <div class="ai-header">
                <div class="ai-title">
                    {domain_info["icon"]} Assistant {domain_info["name"]}
                </div>
            </div>
            <div class="ai-chat-container">
    ''', unsafe_allow_html=True)
    
    # Gestion de l'historique de chat
    chat_key = f"chat_{domain}"
    if chat_key not in st.session_state:
        # Message de bienvenue initial
        st.session_state[chat_key] = [
            {
                "role": "assistant", 
                "content": f"👋 Bonjour ! Je suis votre assistant IA spécialisé dans le domaine {domain_info['name']}. Comment puis-je vous aider aujourd'hui ?"
            }
        ]
    
    # Afficher l'historique de chat
    for message in st.session_state[chat_key]:
        if message["role"] == "user":
            st.markdown(f'<div class="message user-message"><strong>Vous:</strong><br>{message["content"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="message ai-message"><strong>Assistant:</strong><br>{message["content"]}</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Zone de saisie
    st.markdown('<div class="ai-input-container">', unsafe_allow_html=True)
    
    with st.form(f"ai_chat_form_{domain}"):
        user_input = st.text_area(
            "Votre message:", 
            key=f"ai_input_{domain}", 
            placeholder=f"Posez votre question sur le domaine {domain_info['name']}...",
            height=80
        )
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            send_btn = st.form_submit_button("📤 Envoyer", use_container_width=True)
        
        with col2:
            clear_btn = st.form_submit_button("🗑️ Effacer l'historique", use_container_width=True)
    
    if clear_btn:
        st.session_state[chat_key] = [
            {
                "role": "assistant", 
                "content": f"👋 Bonjour ! Je suis votre assistant IA spécialisé dans le domaine {domain_info['name']}. Comment puis-je vous aider aujourd'hui ?"
            }
        ]
        st.rerun()
    
    if send_btn and user_input.strip():
        # Ajouter le message utilisateur
        st.session_state[chat_key].append({"role": "user", "content": user_input})
        
        # Simuler une réponse de l'IA (remplacer par votre API)
        ai_response = f"""
🔍 **Analyse du domaine {domain_info['name']}**

**Votre question :** "{user_input}"

💡 **Réponse :** Je traite actuellement votre demande avec les données réelles du système {domain_info['name']}. 

📊 **Recommandations :**
- Consultez le dashboard {domain_info['name']} pour des insights détaillés
- Analysez les KPIs récents dans votre domaine
- Contactez l'équipe technique pour des données spécifiques

🔄 *Cette réponse est simulée. Connectez l'API pour des réponses réelles.*
        """
        
        # Ajouter la réponse de l'IA
        st.session_state[chat_key].append({"role": "assistant", "content": ai_response})
        st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Bouton pour fermer le popup
    st.markdown('</div></div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([2, 1, 2])
    with col2:
        if st.button("Fermer l'Assistant", key=f"close_ai_{domain}", use_container_width=True):
            st.session_state[f"ai_popup_{domain}"] = False
            st.rerun()

def create_dashboard_page():
    """Crée la page dashboard avec sidebar et PowerBI"""
    
    if not st.session_state.get("authenticated", False):
        st.error("❌ Vous devez être connecté pour accéder au dashboard")
        st.session_state.page = "login"
        st.rerun()
        return
    
    user_role = st.session_state.get("user_role", "admin")
    user_name = st.session_state.get("user_name", "Utilisateur")
    
    # CSS pour le dashboard
    st.markdown("""
    <style>
    /* Sidebar styling */
    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #2c3e50 0%, #34495e 100%);
        min-width: 300px;
        max-width: 300px;
    }}
    
    [data-testid="stSidebar"] .stButton button {{
        width: 100%;
        background: rgba(255,255,255,0.1);
        color: white;
        border: 1px solid rgba(255,255,255,0.2);
        padding: 0.75rem;
        border-radius: 10px;
        transition: all 0.3s ease;
        margin: 0.2rem 0;
    }}
    
    [data-testid="stSidebar"] .stButton button:hover {{
        background: rgba(255,255,255,0.2);
        border-color: rgba(255,255,255,0.4);
        transform: translateX(5px);
    }}
    
    /* Main content area */
    .main .block-container {{
        padding-top: 2rem;
        padding-left: 2rem;
        padding-right: 2rem;
    }}
    
    /* PowerBI container */
    .powerbi-container {{
        background: white;
        border-radius: 15px;
        padding: 1rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 2rem;
        height: 700px;
        border: 1px solid #e0e0e0;
    }}
    
    /* Header styling */
    .dashboard-header {{
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 2rem;
        border-left: 5px solid #667eea;
    }}
    
    /* AI Assistant button */
    .ai-assistant-btn {{
        position: fixed;
        bottom: 2rem;
        right: 2rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 50%;
        width: 70px;
        height: 70px;
        font-size: 1.5rem;
        cursor: pointer;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        transition: all 0.3s ease;
        z-index: 100;
    }}
    
    .ai-assistant-btn:hover {{
        transform: scale(1.1);
        box-shadow: 0 6px 20px rgba(0,0,0,0.3);
    }}
    </style>
    """, unsafe_allow_html=True)
    
    # Déterminer le domaine actuel
    if "current_domain" not in st.session_state:
        st.session_state.current_domain = user_role if user_role != "admin" else "direction"
    
    # Sidebar
    with st.sidebar:
        # Logo
        logo_base64 = get_image_base64(r"C:\Users\waelg\OneDrive\Bureau\4DS\BI\dataset\src\resources\logo.png")
        if logo_base64:
            st.markdown(f'''
            <div style="text-align: center; margin-bottom: 2rem;">
                <img src="data:image/png;base64,{logo_base64}" alt="Hotel Logo" style="max-width: 150px; border-radius: 15px;">
            </div>
            ''', unsafe_allow_html=True)
        else:
            st.markdown('''
            <div style="text-align: center; margin-bottom: 2rem;">
                <div style="width: 150px; height: 150px; background: rgba(255,255,255,0.2); border-radius: 15px; display: flex; align-items: center; justify-content: center; font-size: 3rem; margin: 0 auto;">🏨</div>
            </div>
            ''', unsafe_allow_html=True)
        
        # Informations utilisateur
        st.markdown(f'''
        <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px; margin-bottom: 2rem; text-align: center; color: white;">
            <h3 style="margin: 0; color: white;">👋 {user_name}</h3>
            <p style="margin: 0; opacity: 0.8;">Domaine: {DOMAINS.get(user_role, {}).get('name', user_role.title())}</p>
        </div>
        ''', unsafe_allow_html=True)
        
        # Navigation par domaine
        st.markdown("### 📊 Domaines")
        
        # Afficher les domaines selon le rôle
        if user_role == "admin":
            available_domains = list(DOMAINS.keys())
        else:
            available_domains = [user_role]
        
        for domain in available_domains:
            domain_info = DOMAINS[domain]
            if st.button(f"{domain_info['icon']} {domain_info['name']}", key=f"nav_{domain}"):
                st.session_state.current_domain = domain
                st.rerun()
        
        # Bouton de déconnexion
        st.markdown("---")
        if st.button("🚪 Déconnexion", key="logout_btn", use_container_width=True):
            st.session_state.clear()
            st.session_state.page = "welcome"
            st.rerun()
    
    # Contenu principal
    current_domain_info = DOMAINS[st.session_state.current_domain]
    
    # Header du dashboard
    st.markdown(f'''
    <div class="dashboard-header">
        <h1 style="margin: 0; color: #333;">{current_domain_info['icon']} Dashboard {current_domain_info['name']}</h1>
        <p style="margin: 0; color: #666; font-size: 1.1rem;">Connecté en tant que <strong>{user_name}</strong> | Domaine: <strong>{current_domain_info['name']}</strong></p>
    </div>
    ''', unsafe_allow_html=True)
    
    # PowerBI Dashboard
    powerbi_url = get_powerbi_url(st.session_state.current_domain)
    powerbi_description = get_powerbi_description(st.session_state.current_domain)
    
    st.markdown(f'''
    <div class="powerbi-container">
        <h3 style="margin-top: 0; color: #333;">📊 {powerbi_description}</h3>
        <iframe src="{powerbi_url}" width="100%" height="100%" frameborder="0" style="border-radius: 10px;"></iframe>
    </div>
    ''', unsafe_allow_html=True)
    
    # Bouton Assistant IA
    col1, col2, col3 = st.columns([2, 1, 2])
    with col2:
        if st.button("🤖 Ouvrir l'Assistant IA", key="ai_assistant_btn", use_container_width=True):
            st.session_state[f"ai_popup_{st.session_state.current_domain}"] = True
            st.rerun()
    
    # Afficher le popup de l'assistant IA si demandé
    if st.session_state.get(f"ai_popup_{st.session_state.current_domain}", False):
        create_ai_assistant_popup(st.session_state.current_domain)

def main():
    """Fonction principale de l'application"""
    
    # Initialiser la session
    if "page" not in st.session_state:
        st.session_state.page = "welcome"
    
    if "show_presentation" not in st.session_state:
        st.session_state.show_presentation = False
    
    # Afficher la page appropriée
    if st.session_state.page == "welcome":
        create_welcome_page()
        if st.session_state.show_presentation:
            create_presentation_popup()
    elif st.session_state.page == "login":
        create_login_page()
    elif st.session_state.page == "dashboard":
        create_dashboard_page()

if __name__ == "__main__":
    main()



