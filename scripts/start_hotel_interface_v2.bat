@echo off
echo ========================================
echo    🏨 SYSTEME IA HOTELIER V2.0
echo ========================================
echo.

echo 🔍 Verification des fichiers requis...
if not exist "logo.png" (
    echo ⚠️  Fichier logo.png non trouve - creation d'un logo temporaire...
    echo 📝 Veuillez ajouter votre logo.png dans le dossier
)

if not exist "arriereplan.png" (
    echo ⚠️  Fichier arriereplan.png non trouve - utilisation d'arriere-plan par defaut...
    echo 📝 Veuillez ajouter votre arriereplan.png dans le dossier
)

if not exist "Brown and White Minimalist Hotel Presentation.pptx" (
    echo ⚠️  Fichier de presentation non trouve...
    echo 📝 Veuillez ajouter votre fichier PowerPoint dans le dossier
)

echo.
echo 🚀 Demarrage de l'API FastAPI...
start "API FastAPI" cmd /k "python main_multi_assistants.py"

echo ⏳ Attente du demarrage de l'API (10 secondes)...
timeout /t 10 /nobreak > nul

echo.
echo 🌐 Demarrage de l'interface Streamlit...
start "Interface Streamlit" cmd /k "python -m streamlit run streamlit_hotel_interface_v2.py --server.port=8501 --server.address=0.0.0.0"

echo ⏳ Attente du demarrage de Streamlit (5 secondes)...
timeout /t 5 /nobreak > nul

echo.
echo 🌍 Demarrage de Ngrok...
start "Ngrok" cmd /k "ngrok http 8501"

echo.
echo ✅ SYSTEME DEMARRE AVEC SUCCES !
echo.
echo 📊 Interface locale: http://localhost:8501
echo 🌐 Interface publique: https://[ngrok-url]
echo 🔧 API: http://localhost:8000
echo 📚 Documentation API: http://localhost:8000/docs
echo.
echo 🎯 Fonctionnalites disponibles:
echo    • Page d'accueil animee avec logo et arriere-plan
echo    • Authentification par role
echo    • 5 dashboards Power BI integres
echo    • Assistants IA specialises avec popups
echo    • Presentation PowerPoint integree
echo.
echo 💡 Conseils:
echo    • Utilisez les identifiants de test pour vous connecter
echo    • Chaque role a acces a son domaine specifique
echo    • Cliquez sur l'icone IA pour ouvrir l'assistant
echo.
echo 🔄 Pour arreter le systeme, fermez toutes les fenetres
echo.
pause
