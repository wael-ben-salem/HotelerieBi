@echo off
echo 🏨 Démarrage du Système Hôtelier Multi-Assistants
echo ================================================

echo.
echo 📋 Vérification des services...
echo.

REM Vérifier si l'API est en cours d'exécution
netstat -an | findstr :8000 >nul
if %errorlevel% equ 0 (
    echo ✅ API FastAPI: En cours d'exécution sur le port 8000
) else (
    echo ❌ API FastAPI: Non démarrée
    echo    Démarrez avec: python main_multi_assistants.py
)

REM Vérifier si Streamlit est en cours d'exécution
netstat -an | findstr :8501 >nul
if %errorlevel% equ 0 (
    echo ✅ Interface Streamlit: En cours d'exécution sur le port 8501
) else (
    echo ❌ Interface Streamlit: Non démarrée
    echo    Démarrez avec: python -m streamlit run streamlit_hotel_interface.py --server.port=8501 --server.address=0.0.0.0
)

echo.
echo 🌐 Accès aux interfaces:
echo    • Interface locale: http://localhost:8501
echo    • API locale: http://localhost:8000
echo    • Documentation API: http://localhost:8000/docs
echo.

echo 🔐 Comptes de test disponibles:
echo    • admin / admin123 (accès complet)
echo    • finance / finance123 (accès Finance uniquement)
echo    • marketing / marketing123 (accès Marketing uniquement)
echo    • operations / operations123 (accès Opérations uniquement)
echo    • relations_client / client123 (accès Relations Client uniquement)
echo    • direction / direction123 (accès Direction uniquement)
echo.

echo 📊 Dashboard Power BI intégré:
echo    • Direction: Dashboard Power BI intégré
echo    • Autres domaines: Dashboards par défaut (à configurer)
echo.

echo 🚀 Prêt pour les tests!
echo    Ouvrez http://localhost:8501 dans votre navigateur
echo.

pause

