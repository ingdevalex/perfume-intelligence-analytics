@echo off

echo ==========================================
echo PERFUME INTELLIGENCE PROJECT SETUP
echo ==========================================
echo.

REM ==============================
REM CREAR ESTRUCTURA DE CARPETAS
REM ==============================

mkdir data 2>nul
mkdir data\raw 2>nul
mkdir data\processed 2>nul

mkdir outputs 2>nul
mkdir outputs\charts 2>nul
mkdir outputs\reports 2>nul
mkdir outputs\tables 2>nul
mkdir outputs\insights 2>nul

mkdir src 2>nul
mkdir src\phase_1 2>nul
mkdir src\phase_2 2>nul
mkdir src\phase_3 2>nul
mkdir src\utils 2>nul

REM ==============================
REM ARCHIVOS PRINCIPALES
REM ==============================

if not exist README.md (
    type nul > README.md
)

if not exist requirements.txt (
    type nul > requirements.txt
)

if not exist main.py (
    type nul > main.py
)

if not exist .gitignore (
    type nul > .gitignore
)

if not exist LICENSE (
    type nul > LICENSE
)

REM ==============================
REM PAQUETES PYTHON
REM ==============================

if not exist src\__init__.py (
    type nul > src\__init__.py
)

if not exist src\phase_1\__init__.py (
    type nul > src\phase_1\__init__.py
)

if not exist src\phase_2\__init__.py (
    type nul > src\phase_2\__init__.py
)

if not exist src\phase_3\__init__.py (
    type nul > src\phase_3\__init__.py
)

if not exist src\utils\__init__.py (
    type nul > src\utils\__init__.py
)

echo.
echo ==========================================
echo Estructura validada correctamente
echo No se sobrescribieron archivos existentes
echo ==========================================
echo.

pause