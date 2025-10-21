# Script de déploiement avec Ngrok pour l'Assistant IA Hôtelier Multi-Assistants (Windows PowerShell)
Write-Host "🏨 Déploiement Assistant IA Hôtelier avec Ngrok" -ForegroundColor Cyan
Write-Host "==============================================" -ForegroundColor Cyan

# Vérification de Ngrok
if (-not (Get-Command ngrok -ErrorAction SilentlyContinue)) {
    Write-Host "❌ Ngrok n'est pas installé. Installation en cours..." -ForegroundColor Red
    
    # Vérifier si ngrok.exe existe déjà
    if (-not (Test-Path "ngrok.exe")) {
        Write-Host "📥 Téléchargement de Ngrok pour Windows..." -ForegroundColor Yellow
        try {
            Invoke-WebRequest -Uri "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-windows-amd64.zip" -OutFile "ngrok.zip"
            Expand-Archive -Path "ngrok.zip" -DestinationPath "." -Force
            Remove-Item "ngrok.zip"
            Write-Host "✅ Ngrok installé" -ForegroundColor Green
        }
        catch {
            Write-Host "❌ Erreur lors de l'installation de Ngrok" -ForegroundColor Red
            Write-Host "📝 Veuillez installer Ngrok manuellement: https://ngrok.com/download" -ForegroundColor Yellow
            exit 1
        }
    }
    else {
        Write-Host "✅ Ngrok trouvé localement" -ForegroundColor Green
    }
}
else {
    Write-Host "✅ Ngrok est déjà installé" -ForegroundColor Green
}

# Vérification des prérequis
Write-Host "🔍 Vérification des prérequis..." -ForegroundColor Cyan

# Vérifier Python
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "❌ Python n'est pas installé" -ForegroundColor Red
    exit 1
}

# Vérifier les dépendances
Write-Host "📦 Vérification des dépendances Python..." -ForegroundColor Cyan
try {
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
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ Installation des dépendances requise" -ForegroundColor Red
        Write-Host "📝 Exécutez: pip install -r requirements.txt" -ForegroundColor Yellow
        exit 1
    }
}
catch {
    Write-Host "❌ Erreur lors de la vérification des dépendances" -ForegroundColor Red
    exit 1
}

# Création des répertoires nécessaires
Write-Host "📁 Création des répertoires..." -ForegroundColor Cyan
New-Item -ItemType Directory -Path "data" -Force | Out-Null
New-Item -ItemType Directory -Path "vector_stores\finance" -Force | Out-Null
New-Item -ItemType Directory -Path "vector_stores\marketing" -Force | Out-Null
New-Item -ItemType Directory -Path "vector_stores\operations" -Force | Out-Null
New-Item -ItemType Directory -Path "vector_stores\relations_client" -Force | Out-Null
New-Item -ItemType Directory -Path "vector_stores\direction" -Force | Out-Null
New-Item -ItemType Directory -Path "logs" -Force | Out-Null

# Copie des fichiers CSV vers le dossier data
Write-Host "📋 Copie des données..." -ForegroundColor Cyan
$csvFiles = @(
    "DIM-Amenities-Used.csv",
    "DIM-Booking-Channel.csv",
    "DIM-Date.csv",
    "DIM-Guest-Info.csv",
    "DIM-Payment-Method.csv",
    "DIM-Room-Type.csv",
    "DIM-Special-Requests.csv",
    "DIM-Stay-Reason.csv",
    "KPI-s-Direction.csv",
    "KPI-s-Finance.csv",
    "KPI-s-Marketing.csv",
    "KPI-s-Operations.csv",
    "KPI-s-Relations-Client.csv",
    "Mesures.csv",
    "Reservation-Facts.csv"
)

foreach ($file in $csvFiles) {
    if (Test-Path $file) {
        Copy-Item $file "data\" -Force
        Write-Host "   ✓ Copié $file" -ForegroundColor Green
    }
    else {
        Write-Host "   ⚠️ Fichier non trouvé: $file" -ForegroundColor Yellow
    }
}

Write-Host ""
Write-Host "🚀 Démarrage des services..." -ForegroundColor Cyan

# Démarrage de l'API FastAPI en arrière-plan
Write-Host "🔧 Démarrage de l'API FastAPI Multi-Assistants..." -ForegroundColor Cyan
$fastapiJob = Start-Job -ScriptBlock {
    Set-Location $using:PWD
    python main_multi_assistants.py
}

# Attendre que l'API soit prête
Write-Host "🔍 Vérification de l'API FastAPI..." -ForegroundColor Cyan
for ($i = 1; $i -le 10; $i++) {
    try {
        $response = Invoke-WebRequest -Uri "http://localhost:8000/health" -TimeoutSec 2 -ErrorAction SilentlyContinue
        if ($response.StatusCode -eq 200) {
            Write-Host "✅ API FastAPI démarrée sur http://localhost:8000" -ForegroundColor Green
            break
        }
    }
    catch {
        Write-Host "⏳ Attente du démarrage de l'API... ($i/10)" -ForegroundColor Yellow
        Start-Sleep -Seconds 2
    }
}

# Démarrage de Streamlit en arrière-plan
Write-Host "💻 Démarrage de l'interface Streamlit Multi-Assistants..." -ForegroundColor Cyan
$streamlitJob = Start-Job -ScriptBlock {
    Set-Location $using:PWD
    streamlit run streamlit_multi_assistants.py --server.port=8501 --server.address=0.0.0.0
}

# Attendre que Streamlit soit prêt
Write-Host "🔍 Vérification de Streamlit..." -ForegroundColor Cyan
for ($i = 1; $i -le 10; $i++) {
    try {
        $response = Invoke-WebRequest -Uri "http://localhost:8501" -TimeoutSec 2 -ErrorAction SilentlyContinue
        if ($response.StatusCode -eq 200) {
            Write-Host "✅ Streamlit démarré sur http://localhost:8501" -ForegroundColor Green
            break
        }
    }
    catch {
        Write-Host "⏳ Attente du démarrage de Streamlit... ($i/10)" -ForegroundColor Yellow
        Start-Sleep -Seconds 2
    }
}

# Démarrage de Ngrok pour Streamlit
Write-Host "🌐 Démarrage de Ngrok pour Streamlit..." -ForegroundColor Cyan
$ngrokStreamlitJob = Start-Job -ScriptBlock {
    Set-Location $using:PWD
    .\ngrok.exe http 8501 --log=stdout
}

# Démarrage de Ngrok pour FastAPI
Write-Host "🌐 Démarrage de Ngrok pour FastAPI..." -ForegroundColor Cyan
$ngrokFastapiJob = Start-Job -ScriptBlock {
    Set-Location $using:PWD
    .\ngrok.exe http 8000 --log=stdout
}

# Attendre que Ngrok soit prêt
Start-Sleep -Seconds 5

# Récupération des URLs Ngrok
Write-Host "🔍 Récupération des URLs Ngrok..." -ForegroundColor Cyan

# Fonction pour récupérer l'URL Ngrok
function Get-NgrokUrl {
    param($Port)
    try {
        $response = Invoke-RestMethod -Uri "http://localhost:4040/api/tunnels" -ErrorAction SilentlyContinue
        foreach ($tunnel in $response.tunnels) {
            if ($tunnel.config.addr -eq "http://localhost:$Port") {
                return $tunnel.public_url
            }
        }
    }
    catch {
        return $null
    }
}

$streamlitUrl = Get-NgrokUrl -Port 8501
$fastapiUrl = Get-NgrokUrl -Port 8000

Write-Host ""
Write-Host "🎉 DÉPLOIEMENT TERMINÉ !" -ForegroundColor Green
Write-Host "========================" -ForegroundColor Green
Write-Host ""
Write-Host "📱 Services locaux:" -ForegroundColor Cyan
Write-Host "   • Interface Streamlit: http://localhost:8501" -ForegroundColor White
Write-Host "   • API FastAPI: http://localhost:8000" -ForegroundColor White
Write-Host "   • Documentation API: http://localhost:8000/docs" -ForegroundColor White
Write-Host ""
Write-Host "🌐 Services publics (Ngrok):" -ForegroundColor Cyan
if ($streamlitUrl) {
    Write-Host "   • Interface Streamlit: $streamlitUrl" -ForegroundColor Green
}
else {
    Write-Host "   • Interface Streamlit: En cours de démarrage..." -ForegroundColor Yellow
}

if ($fastapiUrl) {
    Write-Host "   • API FastAPI: $fastapiUrl" -ForegroundColor Green
}
else {
    Write-Host "   • API FastAPI: En cours de démarrage..." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "🤖 Assistants IA disponibles:" -ForegroundColor Cyan
Write-Host "   • 💰 Assistant Finance - Analyse financière et KPIs" -ForegroundColor White
Write-Host "   • 📈 Assistant Marketing - Acquisition client et stratégies" -ForegroundColor White
Write-Host "   • ⚙️ Assistant Opérations - Gestion opérationnelle" -ForegroundColor White
Write-Host "   • 👥 Assistant Relations Client - Satisfaction et fidélisation" -ForegroundColor White
Write-Host "   • 🎯 Assistant Direction - Stratégie et KPIs globaux" -ForegroundColor White
Write-Host ""
Write-Host "🔧 Commandes utiles:" -ForegroundColor Cyan
Write-Host "   • Voir les jobs: Get-Job" -ForegroundColor White
Write-Host "   • Arrêter: Stop-Job -Id 1,2,3,4" -ForegroundColor White
Write-Host "   • Status Ngrok: http://localhost:4040" -ForegroundColor White
Write-Host ""
Write-Host "📊 Test rapide:" -ForegroundColor Cyan
if ($fastapiUrl) {
    Write-Host "   Invoke-RestMethod -Uri '$fastapiUrl/ask' -Method POST -Body '{\"query\": \"Quel est le revenu total de l'\''hôtel ?\"}' -ContentType 'application/json'" -ForegroundColor White
}
Write-Host ""
Write-Host "✅ Prêt à utiliser ! Ouvrez l'URL Streamlit dans votre navigateur." -ForegroundColor Green





