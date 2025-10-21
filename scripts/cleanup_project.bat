@echo off
echo ========================================
echo    🧹 NETTOYAGE DU PROJET V2.0
echo ========================================
echo.

echo 🔍 Suppression des anciens fichiers...

REM Supprimer les anciens fichiers de test
if exist "test_*.py" del test_*.py
if exist "demo_*.py" del demo_*.py
if exist "validation_*.py" del validation_*.py

REM Supprimer les anciens scripts
if exist "start_*.bat" del start_*.bat
if exist "setup_*.bat" del setup_*.bat
if exist "migrate_*.bat" del migrate_*.bat
if exist "check_*.bat" del check_*.bat

REM Supprimer les anciens fichiers de configuration
if exist "config.py" del config.py
if exist "prompts.py" del prompts.py

REM Supprimer les anciens fichiers d'interface
if exist "streamlit_*.py" del streamlit_*.py

REM Supprimer les anciens fichiers d'API
if exist "main.py" del main.py
if exist "api_*.py" del api_*.py

REM Supprimer les anciens fichiers d'assistant
if exist "hotel_ai_assistant.py" del hotel_ai_assistant.py

echo ✅ Nettoyage termine
echo.

echo 📁 Structure finale:
echo    📁 src/
echo    │   📁 api/
echo    │   📁 assistants/
echo    │   📁 config/
echo    │   📁 frontend/
echo    │   📁 utils/
echo    │   └── 📁 resources/
echo    📁 data/
echo    📁 scripts/
echo    📁 tests/
echo    📁 docs/
echo.

echo 🚀 Pour demarrer le systeme:
echo    scripts\start_system.bat
echo.

echo 🧪 Pour tester le systeme:
echo    python tests\test_system_v2.py
echo.

pause




