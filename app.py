from flask import Flask, request, jsonify
import time

# [translate:Initialiser l'application Flask]
app = Flask(__name__)

# [translate:Définir l'endpoint de l'API]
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
    
    # [translate:Récupérer les données d'entrée de la requête]
    data = request.get_json()
    
    # [translate:Validation: Vérifier si le texte est présent]
    if not data or 'text' not in data:
        return jsonify({"error": "Aucun texte fourni"}), 400
    
    text = data['text']
    optimized = data.get('optimized', False)  # [translate:Par défaut]: False
    
    # [translate:Démarrer la mesure du temps]
    start_time = time.time()
    
    # TODO: [translate:Ici viendra l'intégration du modèle plus tard]
    # [translate:Actuellement juste un placeholder]
    summary = "Ceci est un résumé placeholder pour les tests"
    
    # [translate:Terminer la mesure du temps et calculer la latence]
    latency_ms = (time.time() - start_time) * 1000
    
    # [translate:Retourner la réponse]
    return jsonify({
        "summary": summary,
        "metrics": {
            "latency_ms": round(latency_ms, 2),
            "energy_wh": 0  # [translate:Sera implémenté plus tard avec CodeCarbon]
        }
    })

# [translate:Démarrer le serveur]
if __name__ == '__main__':
    # debug=True: [translate:Rechargement automatique lors des modifications du code]
    # host='127.0.0.1': [translate:Accessible uniquement localement]
    # port=5000: [translate:Port standard pour Flask]
    app.run(debug=True, host='127.0.0.1', port=5000)
