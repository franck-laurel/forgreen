"""
run.py
[translate:Script pour démarrer l'application Flask]
"""

from app import app

if __name__ == '__main__':
    print("=" * 50)
    print("[translate:Démarrage de l'API Design4Green]")
    print("[translate:API disponible sur]: http://127.0.0.1:5000")
    print("[translate:Endpoint]: POST /summarize")
    print("=" * 50)
    
    # [translate:Démarrer le serveur Flask]
    app.run(
        debug=True,           # [translate:Mode debug pour le développement]
        host='127.0.0.1',     # [translate:Accessible uniquement localement]
        port=5000,            # [translate:Port standard]
        use_reloader=True     # [translate:Rechargement automatique du code]
    )
