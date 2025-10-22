Hotel AI System V3.0 🏨
Système Multi-Assistants IA pour l'Hôtellerie
<p align="center"> <img src="src/hotel_ai_system/static/images/Brown.pdf" alt="Présentation Hôtel" width="600"> </p>
📊 Modélisation des Données et Architecture KPI
🗃️ Modèle de Données en Étoile
<p align="center"> <img src="src/hotel_ai_system/static/images/archit.png" alt="Modèle Complet" width="600"> </p>
🧩 Table de Faits : Reservation Facts
C'est la table principale qui regroupe les mesures et indicateurs quantitatifs relatifs aux réservations :

BookingDate, Check-In Date, Check-Out Date

Guest ID, RoomTypeID, PaymentMethodID, BookingChannelID

Indicateurs : Extra Services Cost, Guest Rating, Loyalty Member, Cancellation Status

📅 Dimensions Connectées
DIM Date : Année, Mois, Semaine, Jour, Trimestre

DIM Room Type : standard, suite, deluxe, etc.

DIM Guest Info : Nom, Nationalité, Programme fidélité

DIM Payment Method : Carte, Espèces, En ligne

DIM Booking Channel : Site web, Agence, Application mobile

DIM Special Requests : Demandes spéciales clients

DIM Amenities Used : Services et équipements utilisés

DIM Stay Reason : Motif du séjour

🎯 Tableau de Bord des KPI par Domaine
🎯 Direction Générale – Performance Globale
<p align="center"> <img src="src/hotel_ai_system/static/images/kpi_direction.png" alt="KPI Direction" width="500"> </p>
KPI	Formule	Objectif
Revenu Total	SUM(Revenu)	Suivre la performance globale des ventes
ADR (Tarif Journalier Moyen)	Revenu Total / Nombre de Chambres Occupées	Analyser la stratégie tarifaire
Taux d'Occupation	(Chambres Occupées / Chambres Disponibles) × 100	Vérifier le remplissage global
RevPAR	ADR × Taux d'Occupation	Mesurer la rentabilité par chambre
Taux d'Annulation Global	(Réservations Annulées / Réservations Totales) × 100	Détecter les risques et pertes
Top 5 Pays Clients	TOPN(5, SUMMARIZE(Réservations, Pays, SUM(Revenu)))	Identifier les marchés porteurs
Évolution Mensuelle	COUNT(Réservations[ID]) PAR Mois	Identifier la saisonnalité
Indice de Performance Globale	(Indice Revenu + Indice Occupation + Indice Satisfaction) / 3	Mesure composite de performance
📈 Responsable Marketing/Ventes – Demande et Canaux
<p align="center"> <img src="src/hotel_ai_system/static/images/kpi_marketing.png" alt="KPI Marketing" width="500"> </p>
KPI	Formule	Objectif
Réservations par Canal	COUNT(Réservations[ID]) PAR Canal	Identifier les canaux performants
Taux d'Annulation par Canal	(Réservations Annulées / Réservations Totales) × 100	Repérer les canaux à risque
Répartition par Segment	COUNTROWS(Réservations[Segment]) / Total Réservations	Analyser les segments clients
ADR par Segment	SUM(Revenu) / SUM(Chambres Occupées)	Évaluer la rentabilité par segment
Lead Time Moyen	AVERAGE(DATEDIFF(DateRéservation, DateArrivée, JOUR))	Anticiper la demande
Taux de Conversion	(Réservations Confirmées / Demandes Totales) × 100	Mesurer l'efficacité commerciale
ROI Promotionnel	(Revenu Additionnel - Coût Promo) / Coût Promo	Mesurer l'impact marketing
💰 Responsable Financier – Rentabilité et Prévisions
<p align="center"> <img src="src/hotel_ai_system/static/images/kpi_finance.png" alt="KPI Finance" width="500"> </p>
KPI	Formule	Objectif
Revenu Total/Mensuel	SUM(Revenu) par Mois	Évaluer la tendance du CA
ADR & RevPAR	Revenu / Chambres Occupées × Taux d'Occupation	Mesurer la rentabilité réelle
Durée Moyenne de Séjour	AVERAGE(DuréeSéjour)	Optimiser les tarifs longs séjours
Ratio Annulation/Revenu Perdu	(Revenu Annulé / Revenu Total) × 100	Évaluer le risque financier
Prévision de Revenu	Tendance Historique + Ajustement Saisonnier	Planifier le budget
Taux de Marge Opérationnelle	(Bénéfice Net / Revenu Total) × 100	Suivre la rentabilité nette
RevPAR Ajusté	Revenu / (Chambres Disponibles - Chambres Fermées)	Indicateur de productivité
⚙️ Réception/Opérations – Gestion Quotidienne
<p align="center"> <img src="src/hotel_ai_system/static/images/kpi_operations.png" alt="KPI Operations" width="500"> </p>
KPI	Formule	Objectif
Réservations du Jour/Semaine	COUNT(Réservations[ID])	Suivre arrivées/départs
Taux d'Occupation Quotidien	(Chambres Occupées / Chambres Disponibles) × 100	Ajuster les ressources
Taux de No-Show	(No-Shows / Réservations Confirmées) × 100	Réduire les pertes
Lead Time Moyen	AVERAGE(DATEDIFF(DateRéservation, DateArrivée))	Planifier les affectations
Taux de Clients Répétitifs	(Clients Répétitifs / Total Clients) × 100	Suivre la fidélisation
Durée Moyenne de Séjour	Total Nuits / Total Séjours	Prévoir la charge de travail
Taux de Surbooking	(Chambres Surbookées / Total Chambres) × 100	Indicateur de tension
👥 Relation Client – Satisfaction et Fidélisation
<p align="center"> <img src="src/hotel_ai_system/static/images/kpi_relation.png" alt="KPI Relations Client" width="500"> </p>
KPI	Formule	Objectif
Note Moyenne Client	AVERAGE(AvisClient)	Mesurer la satisfaction globale
% de Clients Fidèles	(Membres Fidélité / Total Clients) × 100	Mesurer la fidélité
% de Clients Récurrents	(Clients >1 Séjour / Total Clients) × 100	Suivre la fidélisation
Taux de Réponses aux Demandes	(Demandes Traitées / Total Demandes) × 100	Suivre la réactivité
Indice de Satisfaction Globale	(Note × 0.6 + Fidélité × 0.4)	Indicateur global
Évolution des Avis	MOYENNE(NoteClient) par période	Identifier les baisses
Top 5 Motifs de Séjour	TOPN(5, MotifSéjour)	Comprendre les attentes
🚀 Fonctionnalités Principales
1. Page d'Accueil Animée
Interface moderne avec animations CSS

Logo centré et arrière-plan décoratif

Navigation intuitive (Login / Présentation)

Design responsive et professionnel

2. Système d'Authentification
Login sécurisé par domaine

6 comptes de test prédéfinis

Accès restreint selon le rôle utilisateur

Session persistante

3. Dashboards par Domaine
Finance 💰 : KPIs financiers et revenus

Marketing 📈 : Canaux d'acquisition et stratégies

Opérations ⚙️ : Gestion des chambres et équipements

Relations Client 👥 : Satisfaction et fidélisation

Direction 🎯 : KPIs globaux et stratégie

4. Intégration PowerBI
Dashboards PowerBI intégrés par domaine

URLs configurables dans src/config/powerbi_config.py

Affichage en iframe responsive

5. Assistants IA Spécialisés
5 assistants IA par domaine

Analyse des données CSV réelles (92,000+ lignes)

Réponses contextuelles et précises

Interface de chat popup moderne (vocal et texte)

🏗️ Architecture
text
dataset/
├── data/                   # Fichiers CSV
├── requirements.txt        # Dépendances Python
├── src/
    ├── api/                    # API FastAPI Backend
    │   └── main_multi_assistants.py
    ├── assistants/             # Assistants IA spécialisés
    │   ├── finance_assistant_improved.py
    │   ├── marketing_assistant_improved.py
    │   ├── operations_assistant.py
    │   ├── relations_client_assistant.py
    │   └── direction_assistant.py
    ├── config/                 # Configuration
    │   ├── powerbi_config.py
    │   └── settings.py
    ├── hotel_ai_system/        # Interface frontend
    │   └── static
    │       └── css
    │           └── style.css
    │       └── js
    │           └── script.js
    │       └── images
    │           └── logo.png
    │           └── arriereplan.png
    │           └── Brown.pdf
    │           └── archit.png
    │           └── kpi_direction.png
    │           └── kpi_marketing.png
    │           └── kpi_finance.png
    │           └── kpi_operations.png
    │           └── kpi_relation.png
    └── templates
        └── index.html
    └── main.py
    └── utils/                  # Utilitaires
        └── orchestrator.py
        └── data_loader.py
        └── kpi_calculator.py
        └── email_service.py
📊 Données Supportées
Reservation-Facts.csv : 92,000 réservations

DIM-Guest-Info.csv : 92,000 clients

DIM-Room-Type.csv : Types de chambres

DIM-Payment-Method.csv : Méthodes de paiement

DIM-Booking-Channel.csv : Canaux de réservation

KPI-s-*.csv : KPIs par domaine

📈 Exemples de Questions par Domaine
💰 Finance
"Quel est le revenu total de l'hôtel ?"

"Quelle est la méthode de paiement la plus utilisée ?"

"Quel est le taux d'annulation ?"

"Analysez la rentabilité par type de chambre"

📈 Marketing
"Quel est le canal de réservation le plus efficace ?"

"Quels sont nos segments clients principaux ?"

"Comment analyser les KPIs marketing ?"

"Quelle est la performance des campagnes promotionnelles ?"

⚙️ Opérations
"Quel est le taux d'occupation des chambres ?"

"Quels sont les types de chambres les plus demandés ?"

"Analysez les patterns des invités"

"Comment optimiser la gestion des stocks ?"

👥 Relations Client
"Comment améliorer la satisfaction client ?"

"Analysez le comportement des clients fidèles"

"Quel est le taux de fidélisation ?"

"Quelles sont les principales demandes spéciales ?"

🎯 Direction
"Quels sont nos KPIs principaux cette année ?"

"Analysez les tendances de performance globales"

"Quels sont les insights stratégiques pour 2024 ?"

"Comment se compare notre performance avec l'année dernière ?"

🚀 Démarrage Rapide
Option 1 : Démarrage Manuel
API Backend (Assistant IA)

bash
python -m uvicorn src.api.main_multi_assistants:app --reload --host 0.0.0.0 --port 8000
Interface Frontend (FastAPI)

bash
python -m uvicorn src.hotel_ai_system.main:app --reload --host 0.0.0.0 --port 8002
Ngrok (optionnel - pour partage public)

bash
ngrok http 8002
Option 2 : Script Personnalisé
Créez un fichier start_system.bat (Windows) ou start_system.sh (Linux/Mac) :

Windows (.bat) :

batch
@echo off
echo Démarrage du système Hotel AI V3.0...
start cmd /k "python -m uvicorn src.api.main_multi_assistants:app --reload --host 0.0.0.0 --port 8000"
timeout /t 5
start cmd /k "python -m uvicorn src.hotel_ai_system.main:app --reload --host 0.0.0.0 --port 8002"
echo Système démarré! Accédez à http://localhost:8002
🔑 Comptes de Test
Domaine	Utilisateur	Mot de passe	Accès
Admin	admin	admin123	Tous domaines
Finance	finance	finance123	Finance uniquement
Marketing	marketing	marketing123	Marketing uniquement
Opérations	operations	operations123	Opérations uniquement
Relations Client	relations_client	client123	Relations Client uniquement
Direction	direction	direction123	Direction uniquement
🌐 URLs
Interface Principale : http://localhost:8002

API Backend : http://localhost:8000

Documentation API : http://localhost:8000/docs

Ngrok (si utilisé) : https://votre-url-ngrok.ngrok.io

📱 Fonctionnalités Interface
🏠 Page d'Accueil
Animations CSS fluides et modernes

Logo et arrière-plan personnalisables

Navigation intuitive vers Login/Présentation

Grille des fonctionnalités par domaine

Design entièrement responsive

🔐 Page de Login
Formulaire de connexion sécurisé

Affichage des comptes de test pour démonstration

Validation des identifiants en temps réel

Redirection automatique vers le dashboard approprié

📊 Dashboard Principal
Sidebar avec logo et navigation par domaine

Affichage PowerBI intégré par domaine

Bouton Assistant IA flottant et intuitif

Interface responsive adaptée à tous écrans

Navigation vocale et textuelle

🤖 Assistant IA Popup
Interface de chat moderne avec historique

Réponses basées sur les données CSV réelles

Interface spécialisée par domaine métier

Fonctionnalités vocales et textuelles

Boutons d'action (Envoyer/Effacer/Historique)

🔧 Configuration
PowerBI URLs
Modifier src/config/powerbi_config.py :

python
POWERBI_CONFIG = {
    "finance": {
        "url": "https://app.powerbi.com/reportEmbed?your_finance_report_id",
        "description": "Dashboard Finance - Revenus et Rentabilité"
    },
    "marketing": {
        "url": "https://app.powerbi.com/reportEmbed?your_marketing_report_id", 
        "description": "Dashboard Marketing - Canaux et Acquisition"
    },
    "operations": {
        "url": "https://app.powerbi.com/reportEmbed?your_operations_report_id",
        "description": "Dashboard Opérations - Occupation et Gestion"
    },
    "relations_client": {
        "url": "https://app.powerbi.com/reportEmbed?your_client_report_id",
        "description": "Dashboard Relations Client - Satisfaction et Fidélisation"
    },
    "direction": {
        "url": "https://app.powerbi.com/reportEmbed?your_direction_report_id",
        "description": "Dashboard Direction - KPIs Stratégiques"
    }
}
Assistants IA Spécialisés
Chaque assistant analyse les données CSV spécifiques à son domaine :

💰 Finance : Revenus, KPIs financiers, méthodes de paiement, rentabilité

📈 Marketing : Canaux de réservation, acquisition client, segmentation, ROI

⚙️ Opérations : Occupation des chambres, gestion des équipements, optimisation

👥 Relations Client : Satisfaction client, fidélisation, expérience client

🎯 Direction : KPIs globaux, stratégie d'entreprise, performance globale

📋 Prérequis Techniques
Python 3.8+

FastAPI - Framework web moderne

Uvicorn - Serveur ASGI performant

LlamaIndex - Framework RAG pour les assistants IA

Sentence Transformers - Embeddings pour la sémantique

FAISS - Base de données vectorielle

Pandas - Analyse de données

Plotly/Matplotlib - Visualisations

Jinja2 - Templates HTML

Pillow - Traitement d'images

Installation des Dépendances
bash
# Installation via requirements.txt
pip install -r requirements.txt

# Ou installation manuelle des packages principaux
pip install fastapi uvicorn llama-index llama-index-embeddings-huggingface
pip install sentence-transformers faiss-cpu pandas numpy plotly matplotlib
pip install seaborn python-multipart python-dotenv pydantic requests
pip install jinja2 aiofile Pillow
🛠️ Installation et Déploiement
1. Cloner le Projet
bash
git clone <votre-repository>
cd dataset
2. Configuration de l'Environnement
bash
# Créer un environnement virtuel (optionnel mais recommandé)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
3. Installation des Dépendances
bash
pip install -r requirements.txt
4. Démarrage du Système
bash
# Terminal 1 - Backend API
python -m uvicorn src.api.main_multi_assistants:app --reload --host 0.0.0.0 --port 8000

# Terminal 2 - Frontend Interface  
python -m uvicorn src.hotel_ai_system.main:app --reload --host 0.0.0.0 --port 8002
5. Accès au Système
Ouvrez votre navigateur et allez sur : http://localhost:8002

🎯 Guide d'Utilisation
1. Connexion au Système
Accédez à http://localhost:8002

Utilisez un des comptes de test selon votre domaine

Le système vous redirige automatiquement vers le dashboard approprié

2. Navigation dans les Dashboards
Utilisez la sidebar pour naviguer entre les domaines

Consultez les rapports PowerBI intégrés

Chaque domaine montre des KPIs et visualisations spécifiques

3. Interaction avec l'Assistant IA
Cliquez sur le bouton flottant "Assistant IA"

Posez vos questions en texte ou utilisez la fonction vocale

L'assistant fournit des réponses basées sur les données réelles

Utilisez les boutons pour effacer l'historique ou envoyer de nouvelles questions

4. Analyse des Données
Explorez les différents rapports par domaine

Utilisez l'assistant IA pour des analyses approfondies

Exportez les insights pour vos réunions et décisions

🔍 Dépannage
Problèmes Courants et Solutions
❌ API Backend non accessible
Solution :

bash
# Vérifier que le port 8000 est libre
netstat -ano | findstr :8000  # Windows
lsof -i :8000                 # Linux/Mac

# Redémarrer l'API
python -m uvicorn src.api.main_multi_assistants:app --reload --host 0.0.0.0 --port 8000
❌ Interface Frontend non accessible
Solution :

bash
# Vérifier le port 8002
netstat -ano | findstr :8002

# Redémarrer le frontend
python -m uvicorn src.hotel_ai_system.main:app --reload --host 0.0.0.0 --port 8002
❌ Données non chargées
Solutions :

Vérifier que les fichiers CSV sont dans le dossier data/

Vérifier les noms des fichiers dans le code

Consulter les logs pour les erreurs de chargement

Vérifier les permissions d'accès aux fichiers

❌ Assistant IA ne répond pas
Solutions :

Vérifier que l'API backend tourne sur le port 8000

Vérifier la connexion entre frontend et backend

Consulter les logs de la console navigateur (F12)

Tester l'API directement via http://localhost:8000/docs

📈 Améliorations Futures
Intégration de modèles LLM avancés (GPT-4, Claude, etc.)

Export des rapports en PDF/Excel automatisé

Notifications en temps réel pour les KPIs critiques

API de webhooks pour intégrations externes

Authentification OAuth2 avec providers externes

Base de données persistante (PostgreSQL/MongoDB)

Tests automatisés et CI/CD

Dashboard mobile optimisé

Analyse prédictive et machine learning

Intégration CRM et autres systèmes

🤝 Contribution au Projet
Structure des Fichiers
text
dataset/
├── data/                   # Données CSV
├── tests/                  # Tests automatisés
├── src/
│   ├── api/               # Backend FastAPI
│   ├── assistants/        # Logique des assistants IA
│   ├── config/            # Configuration
│   ├── hotel_ai_system/   # Frontend FastAPI
│   └── utils/             # Utilitaires
└── requirements.txt
Standards de Code
Utiliser Black pour le formatting

Respecter PEP 8

Documenter les fonctions et classes

Ecrire des tests unitaires

📞 Support et Contact
Pour toute question ou problème :
Vérifier les logs dans la console des applications

Consulter la documentation API : http://localhost:8000/docs

Tester les assistants individuellement via l'interface

Vérifier la configuration des URLs PowerBI

Canaux de Support
📧 Email : support@hotel-ai-system.com

🐛 Issues : GitHub Issues

📚 Documentation : Wiki du projet

🏆 Fonctionnalités Avancées
🎤 Interface Vocale
Reconnaissance vocale intégrée

Support multilingue

Commandes vocales naturelles

Feedback audio des réponses

📊 Analytics Temps Réel
Mise à jour en temps réel des dashboards

Alertes automatiques sur les KPIs

Historique des interactions

Métriques d'utilisation

🔒 Sécurité
Authentification par domaine

Sessions sécurisées

Protection CSRF

Validation des données

Hotel AI System V3.0 - 🏨✨
Intelligence Artificielle Multi-Domaines pour l'Hôtellerie Moderne

Développé avec ❤️ pour révolutionner la gestion hôtelière grâce à l'IA