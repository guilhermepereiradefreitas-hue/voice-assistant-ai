@echo off
TITLE Voice Assistant AI Launcher
SETLOCAL EnableDelayedExpansion

:: Get the directory where the batch file is located
cd /d "%~dp0"

echo ==========================================
echo    Lancador do Voice Assistant AI
echo ==========================================

:: --- Backend Setup ---
echo [1/2] Verificando Backend...
cd backend

:: Check if .env exists
if not exist .env (
    echo [AVISO] Arquivo .env nao encontrado no backend.
    echo Criando um .env padrao a partir do .env.example...
    copy .env.example .env
    echo [!] Por favor, edite o arquivo backend\.env e insira sua OPENAI_API_KEY.
)

:: Check for venv
if not exist venv (
    echo [!] Ambiente virtual (venv) nao encontrado. Criando...
    python -m venv venv
    if !ERRORLEVEL! NEQ 0 (
        echo [ERRO] Falha ao criar venv. Verifique se o Python esta instalado e no PATH.
        pause
        exit /b 1
    )
    call venv\Scripts\activate
    echo [!] Instalando dependencias do backend...
    pip install -r requirements.txt
) else (
    call venv\Scripts\activate
)

echo [OK] Backend configurado. Iniciando em nova janela...
start "Voice Assistant - Backend" cmd /k "cd /d %~dp0\backend && call venv\Scripts\activate && uvicorn app.main:app --reload"

:: --- Frontend Setup ---
cd ..
echo [2/2] Verificando Frontend...
cd frontend

:: Check for node_modules
if not exist node_modules (
    echo [!] node_modules nao encontrado. Instalando dependencias...
    call npm install
)

echo [OK] Frontend pronto. Iniciando em nova janela...
start "Voice Assistant - Frontend" cmd /k "cd /d %~dp0\frontend && npm run dev"

cd ..
echo ==========================================
echo    Servidores iniciados!
echo ==========================================
echo.
echo As janelas de comando estao abertas e rodando os servidores.
echo.
echo DICA: Se for a primeira vez, certifique-se de configurar 
echo sua API KEY no arquivo 'backend\.env'.
echo.
pause
