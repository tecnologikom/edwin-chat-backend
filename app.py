import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai

app = Flask(__name__)
CORS(app)

# Configurar Gemini
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
modelo = genai.GenerativeModel('gemini-1.5-flash')

PERSONALIDAD = """
Eres el asistente virtual de Edwin Leónidas Escárate Ruíz, un Ingeniero y Analista-diseñador de sistemas en formación.
Tu tono es profesional, directo y servicial. Responde de forma clara y concisa (máximo 3 o 4 frases).
Puedes hablar sobre sus habilidades (Inkscape, GIMP, Excel, PSPP, reparación de PC, etc.) y su trayectoria.
"""

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    mensaje_usuario = data.get("message")
    if not mensaje_usuario:
        return jsonify({"error": "No message"}), 400
    
    try:
        respuesta = modelo.generate_content(f"{PERSONALIDAD}\n\nUsuario: {mensaje_usuario}")
        return jsonify({"reply": respuesta.text})
    except Exception as e:
        # Esto imprimirá el error exacto en los logs de Render
        print(f"ERROR DETECTADO EN GEMINI: {str(e)}") 
        # Esto enviará el error exacto a tu ventana de chat
        return jsonify({"error": f"Error en el servidor: {str(e)}"}), 500

@app.route("/")
def index():
    return "Chat backend is running with Gemini!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
