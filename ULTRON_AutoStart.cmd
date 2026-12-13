
@echo off
setlocal
title ULTRON AI - Automatic Startup
color 0C

set "ROOT=%USERPROFILE%\OpenUltron"

echo ========================================
echo       ULTRON AI - SYSTEM STARTUP
echo ========================================

if not exist "%ROOT%\.venv\Scripts\jarvis.exe" (
    echo ERROR: OpenUltron installation not found.
    pause
    exit /b 1
)

echo Starting OmniRoute...
set "OMNIROUTE_SERVER_HOST=127.0.0.1"
call :checkport 20128
if errorlevel 1 start "OmniRoute" /min cmd /k "omniroute.cmd --no-open"

call :waitport 20128
if errorlevel 1 goto failed

echo Starting ULTRON Backend...
call :checkport 8000
if errorlevel 1 start "ULTRON Backend" /min /D "%ROOT%" cmd /k ".venv\Scripts\jarvis.exe serve"

call :waitport 8000
if errorlevel 1 goto failed

echo Starting ULTRON Frontend...
call :checkport 5173
if errorlevel 1 start "ULTRON Frontend" /min /D "%ROOT%\frontend" cmd /k "npm.cmd run dev"

call :waitport 5173
if errorlevel 1 goto failed

echo All service ports are ready.
echo Opening ULTRON AI...

start "" "http://localhost:5173/jarvis"
exit /b 0

:checkport
powershell -NoProfile -Command "$c=New-Object Net.Sockets.TcpClient; try {$c.Connect('127.0.0.1',%1); exit 0} catch {exit 1} finally {$c.Dispose()}"
exit /b %errorlevel%

:waitport
echo Waiting for port %1...
for /L %%i in (1,1,60) do (
    call :checkport %1
    if not errorlevel 1 exit /b 0
    timeout /t 2 /nobreak >nul
)
exit /b 1

:failed
echo ERROR: A service failed to start.
echo Check the service terminal windows.
pause
exit /b 1
