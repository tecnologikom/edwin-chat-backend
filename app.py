import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai
from google.genai import types # <-- NUEVA IMPORTACIÓN

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "https://edwinportfoliotech.work.gd"}}, supports_credentials=False)

# Configurar el cliente
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    print("ERROR: La variable GEMINI_API_KEY no está configurada en Render.")
client = genai.Client(api_key=api_key)

PERSONALIDAD = """
Eres el asistente virtual de Edwin Leónidas Escárate Ruíz...
"""

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    mensaje_usuario = data.get("message")
    if not mensaje_usuario:
        return jsonify({"error": "No message"}), 400
    
    try:
        # Llamada a Gemini con configuración explícita
        response = client.models.generate_content(
            model='gemini-3.8-flash',
            contents=f"{PERSONALIDAD}\n\nUsuario: {mensaje_usuario}",
            config=types.GenerateContentConfig(
                temperature=0.7,
                max_output_tokens=200, # Limita la longitud para evitar timeouts
            )
        )
        return jsonify({"reply": response.text})
    except Exception as e:
        # Esto imprimirá el error exacto en los Logs de Render
        print(f"ERROR DETECTADO EN GEMINI: {str(e)}") 
        return jsonify({"error": f"Error interno: {str(e)}"}), 500
