@echo off
echo ========================================
echo    🏨 CONFIGURATION RAPIDE V2.0
echo ========================================
echo.

echo 🎨 Configuration des ressources...
python setup_resources.py

echo.
echo 🔍 Verification des fichiers...
if exist "logo.png" (
    echo ✅ Logo trouve
) else (
    echo ❌ Logo manquant
)

if exist "arriereplan.png" (
    echo ✅ Arriere-plan trouve
) else (
    echo ❌ Arriere-plan manquant
)

if exist "Brown and White Minimalist Hotel Presentation.pptx" (
    echo ✅ Presentation trouvee
) else (
    echo ❌ Presentation manquante
)

echo.
echo 🚀 Demarrage du systeme...
start_hotel_interface_v2.bat

echo.
echo ✅ Configuration terminee !
echo.
echo 📊 Interface: http://localhost:8501
echo 🔧 API: http://localhost:8000
echo.
echo 🔐 Identifiants de test:
echo    • admin / admin123
echo    • finance / finance123
echo    • marketing / marketing123
echo    • operations / operations123
echo    • relations_client / client123
echo    • direction / direction123
echo.
pause
