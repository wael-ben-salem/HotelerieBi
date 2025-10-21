#!/bin/bash

# Script de déploiement avec Ngrok pour l'Assistant IA Hôtelier Multi-Assistants
echo "🏨 Déploiement Assistant IA Hôtelier avec Ngrok"
echo "=============================================="

# Vérification de Ngrok
if ! command -v ngrok &> /dev/null; then
    echo "❌ Ngrok n'est pas installé. Installation en cours..."
    
    # Installation de Ngrok (Windows)
    if [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "win32" ]]; then
        echo "📥 Téléchargement de Ngrok pour Windows..."
        curl -o ngrok.zip https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-windows-amd64.zip
        unzip ngrok.zip
        chmod +x ngrok.exe
        echo "✅ Ngrok installé"
    else
        echo "❌ Système non supporté pour l'installation automatique de Ngrok"
        echo "📝 Veuillez installer Ngrok manuellement: https://ngrok.com/download"
        exit 1
    fi
else
    echo "✅ Ngrok est déjà installé"
fi

# Vérification des prérequis
echo "🔍 Vérification des prérequis..."

# Vérifier Python
if ! command -v python &> /dev/null; then
    echo "❌ Python n'est pas installé"
    exit 1
fi

# Vérifier les dépendances
echo "📦 Vérification des dépendances Python..."
python -c "
import sys
sys.path.append('.')
try:
    from assistants.finance_assistant import FinanceAIAssistant
    from orchestrator import HotelAIOrchestrator
    from main_multi_assistants import app
    import streamlit
    print('✅ Toutes les dépendances sont installées')
except Exception as e:
    print(f'❌ Dépendances manquantes: {e}')
    sys.exit(1)
"

if [ $? -ne 0 ]; then
    echo "❌ Installation des dépendances requise"
    echo "📝 Exécutez: pip install -r requirements.txt"
    exit 1
fi

# Création des répertoires nécessaires
echo "📁 Création des répertoires..."
mkdir -p data
mkdir -p vector_stores/{finance,marketing,operations,relations_client,direction}
mkdir -p logs

# Copie des fichiers CSV vers le dossier data
echo "📋 Copie des données..."
csv_files=(
    "DIM-Amenities-Used.csv"
    "DIM-Booking-Channel.csv"
    "DIM-Date.csv"
    "DIM-Guest-Info.csv"
    "DIM-Payment-Method.csv"
    "DIM-Room-Type.csv"
    "DIM-Special-Requests.csv"
    "DIM-Stay-Reason.csv"
    "KPI-s-Direction.csv"
    "KPI-s-Finance.csv"
    "KPI-s-Marketing.csv"
    "KPI-s-Operations.csv"
    "KPI-s-Relations-Client.csv"
    "Mesures.csv"
    "Reservation-Facts.csv"
)

for file in "${csv_files[@]}"; do
    if [ -f "$file" ]; then
        cp "$file" data/
        echo "   ✓ Copié $file"
    else
        echo "   ⚠️ Fichier non trouvé: $file"
    fi
done

echo ""
echo "🚀 Démarrage des services..."

# Démarrage de l'API FastAPI en arrière-plan
echo "🔧 Démarrage de l'API FastAPI Multi-Assistants..."
python main_multi_assistants.py &
FASTAPI_PID=$!
sleep 5

# Vérification que l'API est démarrée
echo "🔍 Vérification de l'API FastAPI..."
for i in {1..10}; do
    if curl -s http://localhost:8000/health > /dev/null 2>&1; then
        echo "✅ API FastAPI démarrée sur http://localhost:8000"
        break
    else
        echo "⏳ Attente du démarrage de l'API... ($i/10)"
        sleep 2
    fi
done

# Démarrage de Streamlit en arrière-plan
echo "💻 Démarrage de l'interface Streamlit Multi-Assistants..."
streamlit run streamlit_multi_assistants.py --server.port=8501 --server.address=0.0.0.0 &
STREAMLIT_PID=$!
sleep 5

# Vérification que Streamlit est démarré
echo "🔍 Vérification de Streamlit..."
for i in {1..10}; do
    if curl -s http://localhost:8501 > /dev/null 2>&1; then
        echo "✅ Streamlit démarré sur http://localhost:8501"
        break
    else
        echo "⏳ Attente du démarrage de Streamlit... ($i/10)"
        sleep 2
    fi
done

# Démarrage de Ngrok pour Streamlit
echo "🌐 Démarrage de Ngrok pour Streamlit..."
ngrok http 8501 --log=stdout > ngrok_streamlit.log &
NGROK_STREAMLIT_PID=$!
sleep 3

# Démarrage de Ngrok pour FastAPI
echo "🌐 Démarrage de Ngrok pour FastAPI..."
ngrok http 8000 --log=stdout > ngrok_fastapi.log &
NGROK_FASTAPI_PID=$!
sleep 3

# Récupération des URLs Ngrok
echo "🔍 Récupération des URLs Ngrok..."

# Attendre que Ngrok soit prêt
sleep 5

# Récupération de l'URL Streamlit
STREAMLIT_URL=$(curl -s http://localhost:4040/api/tunnels | python -c "
import sys, json
try:
    data = json.load(sys.stdin)
    for tunnel in data['tunnels']:
        if tunnel['config']['addr'] == 'http://localhost:8501':
            print(tunnel['public_url'])
            break
except:
    pass
" 2>/dev/null)

# Récupération de l'URL FastAPI
FASTAPI_URL=$(curl -s http://localhost:4040/api/tunnels | python -c "
import sys, json
try:
    data = json.load(sys.stdin)
    for tunnel in data['tunnels']:
        if tunnel['config']['addr'] == 'http://localhost:8000':
            print(tunnel['public_url'])
            break
except:
    pass
" 2>/dev/null)

echo ""
echo "🎉 DÉPLOIEMENT TERMINÉ !"
echo "========================"
echo ""
echo "📱 Services locaux:"
echo "   • Interface Streamlit: http://localhost:8501"
echo "   • API FastAPI: http://localhost:8000"
echo "   • Documentation API: http://localhost:8000/docs"
echo ""
echo "🌐 Services publics (Ngrok):"
if [ ! -z "$STREAMLIT_URL" ]; then
    echo "   • Interface Streamlit: $STREAMLIT_URL"
else
    echo "   • Interface Streamlit: En cours de démarrage..."
fi

if [ ! -z "$FASTAPI_URL" ]; then
    echo "   • API FastAPI: $FASTAPI_URL"
else
    echo "   • API FastAPI: En cours de démarrage..."
fi

echo ""
echo "🤖 Assistants IA disponibles:"
echo "   • 💰 Assistant Finance - Analyse financière et KPIs"
echo "   • 📈 Assistant Marketing - Acquisition client et stratégies"
echo "   • ⚙️ Assistant Opérations - Gestion opérationnelle"
echo "   • 👥 Assistant Relations Client - Satisfaction et fidélisation"
echo "   • 🎯 Assistant Direction - Stratégie et KPIs globaux"
echo ""
echo "🔧 Commandes utiles:"
echo "   • Voir les logs: tail -f ngrok_streamlit.log ngrok_fastapi.log"
echo "   • Arrêter: pkill -f 'python main_multi_assistants.py' && pkill -f 'streamlit' && pkill -f 'ngrok'"
echo "   • Status Ngrok: http://localhost:4040"
echo ""
echo "📊 Test rapide:"
echo "   curl -X POST $FASTAPI_URL/ask -H 'Content-Type: application/json' -d '{\"query\": \"Quel est le revenu total de l'\''hôtel ?\"}'"
echo ""
echo "✅ Prêt à utiliser ! Ouvrez l'URL Streamlit dans votre navigateur."





