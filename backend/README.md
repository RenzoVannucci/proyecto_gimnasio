# Backend FastAPI

Estructura básica del backend con FastAPI.

## Ejecutar localmente

1. Crear un virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Instalar dependencias:

```powershell
pip install -r requirements.txt
```

3. Ejecutar el servidor:

```powershell
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

4. Probar la API en:

- http://127.0.0.1:8000
- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/redoc
