# app.py
from flask import Flask, request, jsonify
from utils.metrics import measure_once  # doit renvoyer latency_ms, energy_Wh, rss_MiB

app = Flask(__name__)

@app.post("/summarize")
def summarize():
    """
    Endpoint de résumé de texte.
    Attend: {"text": "...", "optimized": true|false}
    Retourne: résumé + métriques (latence, énergie, mémoire)
    """
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    optimized = bool(data.get("optimized", False))

    # Validations
    if not text:
        return jsonify({"error": "Aucun texte fourni"}), 400
    if len(text) > 4000:
        return jsonify({"error": "Texte > 4000 caractères"}), 400

    # --- Fonction d'inférence (placeholder à remplacer par le vrai modèle) ---
    def infer():
        # TODO: remplacer par l'appel au modèle (tokenizer/generate)
        # Placeholder ~12 mots pour respecter la contrainte 10–15
        return "Ceci est un résumé placeholder pour tester la chaîne de mesure correctement"

    # Mesure par requête autour de l'inférence
    summary, metrics = measure_once(infer, label="optimized" if optimized else "baseline")

    # Qualité: 10–15 mots
    wc = len(summary.split())
    quality_ok = 10 <= wc <= 15

    # Compatibilité des clés selon ta version de measure_once (energy_Wh vs energy_wh)
    energy_val = metrics.get("energy_Wh", metrics.get("energy_wh", 0.0))

    return jsonify({
        "summary": summary,
        "word_count": wc,
        "quality_ok": quality_ok,
        "optimized": optimized,
        "metrics": {
            "latency_ms": round(metrics.get("latency_ms", 0.0), 2),
            "energy_Wh": float(energy_val),
            "rss_MiB": round(metrics.get("rss_MiB", 0.0), 2)
        }
    }), 200


if __name__ == "__main__":
    # debug=True pratique en dev
    app.run(host="127.0.0.1", port=5000, debug=True)
