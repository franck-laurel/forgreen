import requests

# [translate:Envoyer une requête à l'API]
response = requests.post(
    'http://127.0.0.1:5000/summarize',
    json={
        'text': 'Ceci est un texte de test qui doit être résumé.',
        'optimized': False
    }
)

print("Status Code:", response.status_code)
print("Response:", response.json())
