@echo off
echo.
echo ========================================
echo  🏨 Assistant IA Hôtelier Multi-Assistants
echo  🚀 Déploiement avec Ngrok
echo ========================================
echo.

echo 🔍 Validation du système...
python validate_ngrok_deployment.py
if %errorlevel% neq 0 (
    echo.
    echo ❌ Validation échouée. Veuillez corriger les problèmes avant de continuer.
    pause
    exit /b 1
)

echo.
echo ✅ Validation réussie !
echo.
echo 🚀 Lancement du déploiement...
echo.

powershell -ExecutionPolicy Bypass -File "deploy_with_ngrok.ps1"

echo.
echo 🎉 Déploiement terminé !
echo.
echo 📱 Accédez à l'interface via l'URL Ngrok affichée ci-dessus
echo 🔧 Pour tester: .\test_with_ngrok.ps1
echo.
pause



