@echo off
echo ========================================
echo    🔄 MIGRATION VERS V2.0
echo ========================================
echo.

echo 🛑 Arret de l'ancienne interface...
taskkill /f /im "streamlit.exe" 2>nul
taskkill /f /im "python.exe" /fi "WINDOWTITLE eq Interface Streamlit*" 2>nul

echo ⏳ Attente de l'arret (3 secondes)...
timeout /t 3 /nobreak > nul

echo.
echo 🚀 Demarrage de la nouvelle interface V2.0...
start_v2.bat

echo.
echo ✅ Migration terminee !
echo.
echo 📊 Nouvelle interface: http://localhost:8501
echo.
pause
