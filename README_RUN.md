Instrucciones para ejecutar las pruebas (local):

1) Crear y activar un entorno virtual (recomendado)
   - Windows (PowerShell):
     python -m venv venv
     .\venv\Scripts\Activate.ps1

   - macOS / Linux:
     python3 -m venv venv
     source venv/bin/activate

2) Instalar pytest:
   pip install pytest

3) Ejecutar las pruebas:
   pytest test_top_down.py -v --tb=short

4) Resultado esperado: 3 tests PASSED.

Nota: Si pytest no está instalado en el entorno Jupyter remoto de la plataforma, ejecuta los comandos en tu máquina local.
