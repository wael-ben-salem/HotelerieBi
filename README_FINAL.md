# 🏨 Système Multi-Assistants IA Hôtelier - Version Finale

## 🎯 Vue d'ensemble

Système d'intelligence artificielle multi-assistants spécialisé pour l'hôtellerie, utilisant des données CSV réelles pour fournir des analyses précises et des recommandations stratégiques.

## 🏗️ Architecture

### 5 Assistants IA Spécialisés

1. **💰 Finance** - Analyse financière et KPIs de rentabilité
2. **📈 Marketing** - Canaux de réservation et segments clients  
3. **⚙️ Opérations** - Gestion des chambres et opérations hôtelières
4. **👥 Relations Client** - Satisfaction client et fidélisation
5. **🎯 Direction** - KPIs globaux et stratégie

### Composants Principaux

- **Orchestrateur Central** - Route les questions vers le bon assistant
- **API FastAPI** - Interface REST complète
- **Interface Streamlit** - Interface utilisateur avec authentification
- **Intégration Power BI** - Dashboards intégrés
- **Déploiement Ngrok** - Accès public sécurisé

## 🚀 Démarrage Rapide

### Option 1: Script Automatique (Recommandé)
```bash
start_final_system.bat
```

### Option 2: Démarrage Manuel

1. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

2. **Tester le système**
```bash
python test_system_final.py
```

3. **Démarrer l'API**
```bash
python -m src.api.main_multi_assistants
```

4. **Démarrer l'interface**
```bash
python -m streamlit run src/frontend/streamlit_app.py --server.port=8501 --server.address=0.0.0.0
```

5. **Démarrer Ngrok**
```bash
ngrok http 8501
```

## 📊 Données Supportées

Le système analyse les fichiers CSV suivants :

- `Reservation-Facts.csv` - Données de réservation (92,000 lignes)
- `DIM-Room-Type.csv` - Types de chambres
- `DIM-Payment-Method.csv` - Méthodes de paiement
- `DIM-Booking-Channel.csv` - Canaux de réservation
- `DIM-Guest-Info.csv` - Informations clients
- `KPI-s-Finance.csv` - KPIs financiers
- `KPI-s-Marketing.csv` - KPIs marketing

## 🔧 Fonctionnalités

### Analyse des Données
- **Revenus totaux** et évolution mensuelle
- **Performance des canaux** de réservation
- **Taux d'occupation** des chambres
- **Satisfaction client** et fidélisation
- **KPIs globaux** et insights stratégiques

### Interface Utilisateur
- **Authentification par rôle** (Finance, Marketing, Opérations, Relations Client, Direction)
- **Dashboards Power BI** intégrés
- **Chat IA** isolé par domaine
- **Interface responsive** et moderne

### API REST
- **Endpoints complets** pour chaque assistant
- **Routage intelligent** des questions
- **Documentation automatique** (Swagger)
- **Gestion d'erreurs** robuste

## 🌐 Accès

- **API**: http://localhost:8000
- **Interface**: http://localhost:8501
- **Documentation API**: http://localhost:8000/docs
- **Ngrok**: URL publique fournie par Ngrok

## 📁 Structure du Projet

```
dataset/
├── src/
│   ├── assistants/          # 5 assistants IA spécialisés
│   ├── api/                # API FastAPI
│   ├── frontend/           # Interface Streamlit
│   ├── config/             # Configurations
│   └── utils/              # Utilitaires et orchestrateur
├── data/                   # Fichiers CSV
├── requirements.txt        # Dépendances Python
├── test_system_final.py    # Tests du système
└── start_final_system.bat  # Script de démarrage
```

## 🧪 Tests

Le système inclut des tests complets :

```bash
python test_system_final.py
```

Tests couverts :
- ✅ Importations des modules
- ✅ Initialisation des assistants
- ✅ Fonctionnement de l'orchestrateur
- ✅ API FastAPI
- ✅ Analyse des données CSV

## 🔐 Authentification

### Utilisateurs par Défaut

| Rôle | Utilisateur | Mot de passe | Domaines Accessibles |
|------|-------------|--------------|---------------------|
| Finance | finance@hotel.com | finance123 | Finance |
| Marketing | marketing@hotel.com | marketing123 | Marketing |
| Opérations | operations@hotel.com | operations123 | Opérations |
| Relations Client | client@hotel.com | client123 | Relations Client |
| Direction | direction@hotel.com | direction123 | Tous les domaines |

## 📈 Exemples de Questions

### Finance
- "Quel est le revenu total de l'hôtel ?"
- "Quelle est la méthode de paiement la plus utilisée ?"
- "Quel est le taux d'annulation ?"

### Marketing
- "Quel est le canal de réservation le plus efficace ?"
- "Quels sont nos segments clients ?"
- "Comment analyser les KPIs marketing ?"

### Opérations
- "Quel est le taux d'occupation des chambres ?"
- "Quels sont les types de chambres disponibles ?"
- "Analysez les patterns des invités"

### Relations Client
- "Comment améliorer la satisfaction client ?"
- "Analysez le comportement des clients"
- "Quel est le taux de fidélisation ?"

### Direction
- "Quels sont nos KPIs principaux ?"
- "Analysez les tendances de performance"
- "Quels sont les insights stratégiques ?"

## 🛠️ Maintenance

### Logs
Les logs sont disponibles dans la console de chaque service.

### Redémarrage
Pour redémarrer le système, fermez toutes les fenêtres et relancez `start_final_system.bat`.

### Mise à jour des données
Placez les nouveaux fichiers CSV dans le dossier `data/` et redémarrez le système.

## 🎉 Résumé des Améliorations

✅ **Correction complète** des problèmes d'importation
✅ **Assistants fonctionnels** utilisant les données CSV réelles
✅ **API FastAPI** opérationnelle
✅ **Interface Streamlit** avec authentification
✅ **Intégration Power BI** configurée
✅ **Tests complets** validés
✅ **Architecture propre** et organisée
✅ **Documentation complète**

Le système est maintenant **prêt pour la production** ! 🚀






