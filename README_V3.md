# Hotel AI System V3.0 🏨

## Système Multi-Assistants IA pour l'Hôtellerie

### 🚀 Fonctionnalités Principales

#### 1. **Page d'Accueil Animée**
- Interface moderne avec animations CSS
- Logo centré et arrière-plan décoratif
- Navigation intuitive (Login / Présentation)
- Design responsive et professionnel

#### 2. **Système d'Authentification**
- Login sécurisé par domaine
- 6 comptes de test prédéfinis
- Accès restreint selon le rôle utilisateur
- Session persistante

#### 3. **Dashboards par Domaine**
- **Finance** 💰 : KPIs financiers et revenus
- **Marketing** 📈 : Canaux d'acquisition et stratégies
- **Opérations** ⚙️ : Gestion des chambres et équipements
- **Relations Client** 👥 : Satisfaction et fidélisation
- **Direction** 🎯 : KPIs globaux et stratégie

#### 4. **Intégration PowerBI**
- Dashboards PowerBI intégrés par domaine
- URLs configurables dans `src/config/powerbi_config.py`
- Affichage en iframe responsive

#### 5. **Assistants IA Spécialisés**
- 5 assistants IA par domaine
- Analyse des données CSV réelles (92,000+ lignes)
- Réponses contextuelles et précises
- Interface de chat popup moderne

### 🏗️ Architecture

```
src/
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
├── frontend/               # Interface Streamlit
│   └── streamlit_hotel_interface_v3.py
├── resources/              # Ressources (logo, images)
│   ├── logo.png
│   └── arriereplan.png
└── utils/                  # Utilitaires
    └── orchestrator.py
```

### 📊 Données Supportées

- **Reservation-Facts.csv** : 92,000 réservations
- **DIM-Guest-Info.csv** : 92,000 clients
- **DIM-Room-Type.csv** : Types de chambres
- **DIM-Payment-Method.csv** : Méthodes de paiement
- **DIM-Booking-Channel.csv** : Canaux de réservation
- **KPI-s-*.csv** : KPIs par domaine

### 🚀 Démarrage Rapide

#### Option 1 : Script Automatique
```bash
# Double-cliquer sur le fichier
start_hotel_system_v3.bat
```

#### Option 2 : Démarrage Manuel

1. **API Backend**
```bash
python -m uvicorn src.api.main_multi_assistants:app --reload --host 0.0.0.0 --port 8000
```

2. **Interface Streamlit**
```bash
python -m streamlit run src/frontend/streamlit_hotel_interface_v3.py --server.port=8501 --server.address=0.0.0.0
```

3. **Ngrok (optionnel)**
```bash
ngrok http 8501
```

### 🔑 Comptes de Test

| Domaine | Utilisateur | Mot de passe | Accès |
|---------|-------------|--------------|-------|
| Admin | admin | admin123 | Tous domaines |
| Finance | finance | finance123 | Finance uniquement |
| Marketing | marketing | marketing123 | Marketing uniquement |
| Opérations | operations | operations123 | Opérations uniquement |
| Relations Client | relations_client | client123 | Relations Client uniquement |
| Direction | direction | direction123 | Direction uniquement |

### 🌐 URLs

- **Interface** : http://localhost:8501
- **API** : http://localhost:8000
- **Documentation API** : http://localhost:8000/docs

### 📱 Fonctionnalités Interface

#### Page d'Accueil
- Animations CSS fluides
- Logo et arrière-plan personnalisables
- Navigation vers Login/Présentation
- Grille des fonctionnalités par domaine

#### Page de Login
- Formulaire de connexion sécurisé
- Affichage des comptes de test
- Validation des identifiants
- Redirection automatique vers le dashboard

#### Dashboard Principal
- Sidebar avec logo et navigation
- Affichage PowerBI par domaine
- Bouton Assistant IA flottant
- Interface responsive

#### Assistant IA Popup
- Chat moderne avec historique
- Réponses basées sur les données réelles
- Interface par domaine spécialisé
- Boutons d'action (Envoyer/Effacer)

### 🔧 Configuration

#### PowerBI URLs
Modifier `src/config/powerbi_config.py` :
```python
POWERBI_CONFIG = {
    "finance": {
        "url": "votre_url_powerbi_finance",
        "description": "Dashboard Finance"
    },
    # ... autres domaines
}
```

#### Assistants IA
Chaque assistant analyse les données CSV correspondantes :
- **Finance** : Revenus, KPIs financiers, méthodes de paiement
- **Marketing** : Canaux de réservation, acquisition client
- **Opérations** : Occupation des chambres, gestion des équipements
- **Relations Client** : Satisfaction client, fidélisation
- **Direction** : KPIs globaux, stratégie d'entreprise

### 📋 Prérequis

- Python 3.8+
- Streamlit
- FastAPI
- Pandas
- NumPy
- Requests
- Pillow (pour les images)

### 🛠️ Installation

```bash
# Cloner le projet
git clone <repository>

# Installer les dépendances
pip install -r requirements.txt

# Démarrer le système
start_hotel_system_v3.bat
```

### 🎯 Utilisation

1. **Accéder à l'interface** : http://localhost:8501
2. **Se connecter** avec un des comptes de test
3. **Naviguer** entre les domaines via la sidebar
4. **Consulter** les dashboards PowerBI
5. **Interagir** avec l'Assistant IA via le bouton flottant

### 🔍 Dépannage

#### API non accessible
- Vérifier que le port 8000 est libre
- Redémarrer l'API : `python -m uvicorn src.api.main_multi_assistants:app --reload --host 0.0.0.0 --port 8000`

#### Interface non accessible
- Vérifier que le port 8501 est libre
- Redémarrer Streamlit : `python -m streamlit run src/frontend/streamlit_hotel_interface_v3.py --server.port=8501`

#### Données non chargées
- Vérifier que les fichiers CSV sont dans le dossier `data/`
- Vérifier les logs des assistants pour les erreurs de chargement

### 📈 Améliorations Futures

- [ ] Intégration de modèles LLM avancés
- [ ] Export des rapports en PDF
- [ ] Notifications en temps réel
- [ ] API de webhooks
- [ ] Authentification OAuth2
- [ ] Base de données persistante
- [ ] Tests automatisés

### 📞 Support

Pour toute question ou problème :
1. Vérifier les logs dans la console
2. Consulter la documentation API : http://localhost:8000/docs
3. Tester les assistants individuellement

---

**Hotel AI System V3.0** - Intelligence Artificielle Multi-Domaines pour l'Hôtellerie 🏨✨




