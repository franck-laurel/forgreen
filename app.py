from flask import Flask, request, jsonify
import time

# [Initialiser l'application Flask]
app = Flask(__name__)

# [Définir l'endpoint de l'API]
@app.route('/summarize', methods=['POST'])
def summarize():
    """
    [translate:Endpoint pour la résumé de texte]
    
    [translate:Attend JSON]:
    {
        "text": "[translate:Le texte à résumer]...",
        "optimized": false  // [translate:ou] true
    }
    
    [translate:Retourne]:
    {
        "summary": "[translate:Résumé]...",
        "metrics": {
            "latency_ms": 123.45,
            "energy_wh": 0.001
        }
    }
    """
    
    # [Récupérer les données d'entrée de la requête]
    data = request.get_json()
    
    # [Validation: Vérifier si le texte est présent]
    if not data or 'text' not in data:
        return jsonify({"error": "Aucun texte fourni"}), 400
    
    text = data['text']
    optimized = data.get('optimized', False)  # [translate:Par défaut]: False
    
    # [Démarrer la mesure du temps]
    start_time = time.time()
    
    # TODO: [Ici viendra l'intégration du modèle plus tard]
    # [Actuellement juste un placeholder]
    summary = "Ceci est un résumé placeholder pour les tests"
    
    # [:Terminer la mesure du temps et calculer la latence]
    latency_ms = (time.time() - start_time) * 1000
    
    # [Retourner la réponse]
    return jsonify({
        "summary": summary,
        "metrics": {
            "latency_ms": round(latency_ms, 2),
            "energy_wh": 0  # [Sera implémenté plus tard avec CodeCarbon]
        }
    })


