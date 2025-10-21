@echo off
echo.
echo ========================================
echo  🏨 Assistant IA Hôtelier Multi-Assistants
echo  🚀 Interface Web Complète
echo ========================================
echo.

echo 🔍 Vérification des services...
echo.

REM Vérifier si l'API est déjà en cours
curl -s http://localhost:8000/health >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ API FastAPI déjà en cours sur http://localhost:8000
) else (
    echo ❌ API FastAPI non accessible
    echo 💡 Démarrage de l'API...
    start "API FastAPI" cmd /k "cd /d %~dp0 && python main_multi_assistants.py"
    echo ⏳ Attente du démarrage de l'API...
    timeout /t 10 /nobreak >nul
)

echo.
echo 🌐 Démarrage de Ngrok...
echo.

REM Démarrer Ngrok dans une nouvelle fenêtre
start "Ngrok API" cmd /k "cd /d %~dp0 && ngrok.exe http 8000"

echo ⏳ Attente du démarrage de Ngrok...
timeout /t 5 /nobreak >nul

echo.
echo 💻 Démarrage de l'interface Streamlit...
echo.

REM Démarrer Streamlit dans une nouvelle fenêtre
start "Interface Hôtelière" cmd /k "cd /d %~dp0 && streamlit run streamlit_hotel_interface.py --server.port=8501 --server.address=0.0.0.0"

echo ⏳ Attente du démarrage de Streamlit...
timeout /t 5 /nobreak >nul

echo.
echo 🎉 DÉPLOIEMENT TERMINÉ !
echo ========================
echo.
echo 📱 INTERFACES DISPONIBLES:
echo ✅ API FastAPI: http://localhost:8000
echo ✅ Documentation: http://localhost:8000/docs
echo ✅ Interface Hôtelière: http://localhost:8501
echo ✅ Interface Ngrok: http://localhost:4040
echo.
echo 🌐 ACCÈS PUBLIC:
echo ✅ API publique: https://superindustriously-imperatorial-marcelina.ngrok-free.dev
echo ✅ Documentation publique: https://superindustriously-imperatorial-marcelina.ngrok-free.dev/docs
echo.
echo 🏨 FONCTIONNALITÉS:
echo ✅ Page d'accueil hôtelière
echo ✅ Navigation par domaine (Finance, Marketing, Opérations, Relations Client, Direction)
echo ✅ Dashboards spécialisés pour chaque domaine
echo ✅ Assistants IA intégrés avec chat
echo ✅ Analyses en temps réel
echo ✅ Recommandations personnalisées
echo.
echo 🚀 PRÊT À UTILISER !
echo.
echo 💡 Ouvrez http://localhost:8501 dans votre navigateur
echo.
pause


