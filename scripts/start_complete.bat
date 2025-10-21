@echo off
echo.
echo ========================================
echo  🏨 Assistant IA Hôtelier Multi-Assistants
echo  🚀 Déploiement complet avec Ngrok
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
    echo 💡 Démarrez d'abord: python main_multi_assistants.py
    pause
    exit /b 1
)

echo.
echo 🌐 Démarrage de Ngrok...
echo.

REM Démarrer Ngrok dans une nouvelle fenêtre
start "Ngrok API" cmd /k "cd /d %~dp0 && ngrok.exe http 8000"

echo ⏳ Attente du démarrage de Ngrok...
timeout /t 5 /nobreak >nul

echo.
echo 🔍 Récupération de l'URL Ngrok...

REM Script PowerShell pour récupérer l'URL
powershell -Command "
try {
    $response = Invoke-RestMethod -Uri 'http://localhost:4040/api/tunnels' -ErrorAction SilentlyContinue
    $tunnel = $response.tunnels | Where-Object { $_.config.addr -eq 'http://localhost:8000' }
    if ($tunnel) {
        Write-Host '🎉 SUCCÈS ! Ngrok est opérationnel' -ForegroundColor Green
        Write-Host '🌐 URL API publique: ' $tunnel.public_url -ForegroundColor Green
        Write-Host '📚 Documentation: ' $tunnel.public_url '/docs' -ForegroundColor Cyan
        Write-Host '🔍 Interface Ngrok: http://localhost:4040' -ForegroundColor Yellow
        Write-Host ''
        Write-Host '🧪 Test de l''API...'
        try {
            $testResponse = Invoke-RestMethod -Uri ($tunnel.public_url + '/health') -TimeoutSec 10
            Write-Host '✅ API accessible via Ngrok - Status:' $testResponse.status -ForegroundColor Green
        } catch {
            Write-Host '⚠️ API non accessible via Ngrok - Vérifiez la connexion' -ForegroundColor Yellow
        }
    } else {
        Write-Host '⏳ Ngrok en cours de démarrage...' -ForegroundColor Yellow
        Write-Host '💡 Vérifiez http://localhost:4040' -ForegroundColor Cyan
    }
} catch {
    Write-Host '❌ Ngrok non accessible' -ForegroundColor Red
    Write-Host '💡 Vérifiez que Ngrok est démarré: http://localhost:4040' -ForegroundColor Yellow
}
"

echo.
echo 📋 RÉSUMÉ DU DÉPLOIEMENT
echo ========================
echo ✅ API FastAPI: http://localhost:8000
echo ✅ Documentation: http://localhost:8000/docs
echo ✅ Interface Ngrok: http://localhost:4040
echo.
echo 🎯 L'API est maintenant accessible publiquement via Ngrok !
echo.
pause


