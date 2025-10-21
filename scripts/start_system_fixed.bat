@echo off
echo ========================================
echo    🏨 SYSTEME IA HOTELIER V2.0
echo    Version Corrigee avec Analyse CSV
echo ========================================
echo.

echo 🔍 Verification de l'architecture...
if not exist "src" (
    echo ❌ Dossier src non trouve - Architecture incorrecte
    pause
    exit /b 1
)

echo ✅ Architecture verifiee
echo.

echo 🎨 Configuration des ressources...
python src\utils\setup_resources.py

echo.
echo 🚀 Demarrage de l'API FastAPI...
start "API FastAPI" cmd /k "cd src && python -m api.main_multi_assistants"

echo ⏳ Attente du demarrage de l'API (10 secondes)...
timeout /t 10 /nobreak > nul

echo.
echo 🌐 Demarrage de l'interface Streamlit V2.0...
start "Interface Streamlit V2.0" cmd /k "cd src\frontend && python -m streamlit run streamlit_app.py --server.port=8501 --server.address=0.0.0.0"

echo ⏳ Attente du demarrage de Streamlit (5 secondes)...
timeout /t 5 /nobreak > nul

echo.
echo 🌍 Demarrage de Ngrok...
start "Ngrok" cmd /k "ngrok http 8501"

echo.
echo ✅ SYSTEME V2.0 DEMARRE AVEC SUCCES !
echo.
echo 📊 Interface locale: http://localhost:8501
echo 🌐 Interface publique: https://[ngrok-url]
echo 🔧 API: http://localhost:8000
echo 📚 Documentation API: http://localhost:8000/docs
echo.
echo 🎯 Nouvelles fonctionnalites V2.0:
echo    • Analyse reelle des donnees CSV
echo    • Reponses basees sur les KPIs et dimensions
echo    • Page d'accueil animee avec logo et arriere-plan
echo    • Authentification par role amelioree
echo    • 5 dashboards Power BI integres
echo    • Assistants IA specialises avec popups elegants
echo    • Presentation PowerPoint integree
echo    • Architecture propre et organisee
echo.
echo 💡 Conseils:
echo    • Utilisez les identifiants de test pour vous connecter
echo    • Chaque role a acces a son domaine specifique
echo    • Cliquez sur l'icone IA pour ouvrir l'assistant
echo    • Les reponses sont maintenant basees sur vos donnees CSV
echo.
echo 🔄 Pour arreter le systeme, fermez toutes les fenetres
echo.
pause




