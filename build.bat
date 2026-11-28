@echo off
:parse
IF "%~1"=="" (
py ./src/sistema_especialista.py
)
IF "%~1"=="-b" (
@echo on
echo "Criando base de dados..."
@echo off
py ./src/make_kb.py
)
IF "%~1"=="-t" (
@echo on
echo "Testando base de dados..."
@echo off
py ./src/test_kb.py
)
:endparse
