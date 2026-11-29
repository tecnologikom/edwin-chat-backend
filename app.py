import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai  # <-- NUEVA IMPORTACIÓN

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "https://edwinportfoliotech.work.gd"}}, supports_credentials=False)

# Configurar el nuevo cliente de Gemini
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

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
        # Nueva forma de llamar al modelo con google-genai
        response = client.models.generate_content(
            model='gemini-3.8-flash',  # Modelo actualizado
            contents=f"{PERSONALIDAD}\n\nUsuario: {mensaje_usuario}"
        )
        return jsonify({"reply": response.text})
    except Exception as e:
        print(f"ERROR DETECTADO EN GEMINI: {str(e)}") 
        return jsonify({"error": f"Error en el servidor: {str(e)}"}), 500

@app.route("/")
def index():
    return "Chat backend is running with Gemini (nuevo SDK)!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
