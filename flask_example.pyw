from waitress import serve
from flask import Flask
import logging

# Configurar logging a archivo
logging.basicConfig(filename="server.log", level=logging.INFO)

app = Flask(__name__)

@app.route("/")
def home():
    return "Servidor Flask con Waitress en segundo plano"

if __name__ == "__main__":
    logging.info("Servidor iniciado")
    serve(app, host="0.0.0.0", port=8082)
