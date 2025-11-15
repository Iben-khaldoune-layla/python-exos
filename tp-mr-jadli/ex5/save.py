import json
import os

def save_game(data: dict, path: str):
    try:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        print(f"Partie sauvegardée dans {path}")
    except Exception as e:
        print(f"Erreur lors de la sauvegarde : {e}")

def load_game(path: str) -> dict | None:
    if not os.path.exists(path):
        print("Aucune sauvegarde trouvée.")
        return None
        
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        print(f"Partie chargée depuis {path}")
        return data
    except Exception as e:
        print(f"Erreur lors du chargement : {e}")
        return None