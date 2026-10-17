🚀 Instalación y ejecución

1. Instalar dependencias

Ejecutá el siguiente comando en la terminal para instalar FastAPI y Uvicorn:

python -m pip install fastapi uvicorn

2. Iniciar el servidor

Una vez instaladas las dependencias, ejecutá:

python -m uvicorn main:app --reload

El servidor se iniciará en modo desarrollo y se reiniciará automáticamente cuando detecte cambios en el código.

3. Acceder a la API

Con el servidor en ejecución, podés acceder a los siguientes endpoints:

API: http://127.0.0.1:8000

Documentación interactiva (Swagger UI): http://127.0.0.1:8000/docs

Nota: los pasos son los mismos para ambas partes del TP
