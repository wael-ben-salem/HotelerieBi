# 🏨 Système IA Hôtelier V2.0 - Architecture Propre

## 🏗️ Architecture du Projet

```
📁 dataset/
├── 📁 src/                          # Code source principal
│   ├── 📁 api/                      # API FastAPI
│   │   └── main_multi_assistants.py
│   ├── 📁 assistants/               # Assistants IA spécialisés
│   │   ├── finance_assistant.py
│   │   ├── marketing_assistant.py
│   │   ├── operations_assistant.py
│   │   ├── relations_client_assistant.py
│   │   └── direction_assistant.py
│   ├── 📁 config/                   # Configuration
│   │   ├── settings.py              # Configuration principale
│   │   └── powerbi_config.py        # Configuration Power BI
│   ├── 📁 frontend/                 # Interface Streamlit
│   │   └── streamlit_app.py
│   ├── 📁 utils/                    # Utilitaires
│   │   ├── orchestrator.py          # Orchestrateur central
│   │   └── setup_resources.py       # Configuration des ressources
│   └── 📁 resources/                 # Ressources (logos, images)
│       ├── logo.png
│       ├── arriereplan.png
│       └── Brown and White Minimalist Hotel Presentation.pptx
├── 📁 data/                         # Données CSV
│   ├── KPI-s-Finance.csv
│   ├── KPI-s-Marketing.csv
│   ├── KPI-s-Operations.csv
│   ├── KPI-s-Relations-Client.csv
│   ├── KPI-s-Direction.csv
│   ├── Reservation-Facts.csv
│   ├── DIM-*.csv
│   └── Mesures.csv
├── 📁 scripts/                      # Scripts de démarrage
│   └── start_system.bat
├── 📁 tests/                        # Tests
│   └── test_system_v2.py
├── 📁 docs/                         # Documentation
└── 📄 requirements.txt              # Dépendances Python
```

## 🚀 Démarrage Rapide

### **1. Installation des dépendances**
```bash
pip install -r requirements.txt
```

### **2. Démarrage du système**
```bash
scripts\start_system.bat
```

### **3. Test du système**
```bash
python tests\test_system_v2.py
```

## 🌐 Accès aux Interfaces

- **Interface locale**: http://localhost:8501
- **API**: http://localhost:8000
- **Documentation API**: http://localhost:8000/docs
- **Interface publique**: https://[ngrok-url]

## 🔐 Identifiants de Test

| Utilisateur | Mot de passe | Rôle | Accès |
|-------------|--------------|------|-------|
| admin | admin123 | admin | Tous les domaines |
| finance | finance123 | finance | Finance uniquement |
| marketing | marketing123 | marketing | Marketing uniquement |
| operations | operations123 | operations | Opérations uniquement |
| relations_client | client123 | relations_client | Relations Client uniquement |
| direction | direction123 | direction | Direction uniquement |

## ✨ Fonctionnalités V2.0

### 🎨 **Page d'Accueil Animée**
- Logo personnalisé avec animations CSS
- Arrière-plan personnalisé
- Description du projet avec animations
- Grille des domaines avec effets hover
- Boutons d'action stylisés
- Section des fonctionnalités clés

### 🔐 **Authentification par Rôle**
- Page de connexion avec logo et arrière-plan
- Authentification par rôle
- Accès contrôlé selon les responsabilités
- Interface utilisateur moderne

### 📊 **Dashboards Power BI Intégrés**
- **Finance**: Dashboard financier complet
- **Marketing**: Analyse des canaux de réservation
- **Opérations**: Gestion des chambres et équipements
- **Relations Client**: Satisfaction et fidélisation
- **Direction**: KPIs globaux et stratégie

### 🤖 **Assistants IA avec Popups**
- Popup élégant pour chaque assistant
- Logo dans le header du popup
- Conversation organisée et stylisée
- Historique de chat par domaine
- Interface responsive et moderne

### 📋 **Présentation PowerPoint Intégrée**
- Page de présentation dédiée
- Téléchargement du fichier PowerPoint
- Interface de navigation fluide

## 🛠️ Configuration

### **Ressources Personnalisées**
- **Logo**: `src/resources/logo.png` (200x200px recommandé)
- **Arrière-plan**: `src/resources/arriereplan.png` (1920x1080px recommandé)
- **Présentation**: `src/resources/Brown and White Minimalist Hotel Presentation.pptx`

### **Configuration Power BI**
Modifiez `src/config/powerbi_config.py` pour ajouter vos URLs Power BI.

### **Configuration des Utilisateurs**
Modifiez `src/config/settings.py` pour ajouter/modifier les utilisateurs.

## 🔧 Développement

### **Structure des Modules**
- **API**: FastAPI avec endpoints REST
- **Assistants**: Classes Python spécialisées par domaine
- **Frontend**: Streamlit avec interface moderne
- **Config**: Configuration centralisée
- **Utils**: Fonctions utilitaires partagées

### **Ajout d'un Nouveau Domaine**
1. Créez un nouvel assistant dans `src/assistants/`
2. Ajoutez la configuration dans `src/config/settings.py`
3. Ajoutez l'URL Power BI dans `src/config/powerbi_config.py`
4. Mettez à jour l'orchestrateur dans `src/utils/orchestrator.py`

## 📊 Monitoring

### **Logs**
- **API**: Console de l'API FastAPI
- **Frontend**: Console de Streamlit
- **Ngrok**: Console de Ngrok

### **Tests**
```bash
python tests/test_system_v2.py
```

## 🚀 Déploiement

### **Local**
```bash
scripts\start_system.bat
```

### **Avec Ngrok**
Le script démarre automatiquement Ngrok pour l'accès public.

## 🔄 Mise à Jour

1. Sauvegardez vos fichiers personnalisés
2. Remplacez les fichiers de l'interface
3. Redémarrez le système
4. Testez les fonctionnalités

## 📞 Support

En cas de problème:
1. Vérifiez les logs de l'API et de Streamlit
2. Exécutez le script de test
3. Vérifiez la configuration des ressources
4. Redémarrez le système

## 🎉 Conclusion

Le Système IA Hôtelier V2.0 offre une architecture propre et moderne avec:

- ✅ Architecture organisée et maintenable
- ✅ Page d'accueil animée et professionnelle
- ✅ Authentification par rôle sécurisée
- ✅ 5 dashboards Power BI intégrés
- ✅ Assistants IA spécialisés avec popups élégants
- ✅ Présentation PowerPoint intégrée
- ✅ Interface responsive et moderne
- ✅ Déploiement facile avec Ngrok

**Profitez de votre système d'intelligence artificielle hôtelier ! 🏨✨**




