from fastapi import FastAPI
from a2wsgi import ASGIMiddleware
from waitress import serve

# 1. Creamos la instancia de FastAPI
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "¡Hola desde FastAPI corriendo en Waitress!"}

@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id, "status": "funciona correctamente"}

# 2. Convertimos la app ASGI de FastAPI en una app WSGI compatible
wsgi_app = ASGIMiddleware(app)

if __name__ == "__main__":
    print("Iniciando servidor Waitress en http://localhost:8080")
    
    # 3. Usamos Waitress para servir la aplicación
    serve(wsgi_app, host='0.0.0.0', port=8080, threads=6)