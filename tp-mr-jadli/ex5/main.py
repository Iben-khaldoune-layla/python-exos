import save
import random

SAVE_FILE = 'game_save.json'

def main_loop():
    player = load_or_create_player()
    if not player:
        return

    print(f"\nBienvenue, {player['name']}!")
    print(f"PV: {player['pv']}, Inventaire: {player['inventory']}")

    while player['pv'] > 0:
        action = input("\nQue faire ? (attaquer, fouiller, reposer, quitter) : ").lower()
        
        if action == 'attaquer':
            attack(player)
        elif action == 'fouiller':
            search(player)
        elif action == 'reposer':
            rest(player)
        elif action == 'quitter':
            save.save_game(player, SAVE_FILE)
            print("Partie sauvegardée. Au revoir!")
            break
        else:
            print("Action inconnue.")
            
        if player['pv'] <= 0:
            print("Vous avez été vaincu... Game Over.")

def load_or_create_player() -> dict | None:
    loaded_data = save.load_game(SAVE_FILE)
    if loaded_data:
        choice = input("Continuer la partie précédente ? (o/n) : ").lower()
        if choice == 'o':
            return loaded_data
            
    name = input("Entrez le nom de votre personnage : ")
    if not name:
        print("Le nom ne peut pas être vide.")
        return None
    return {"name": name, "pv": 100, "inventory": []}

def attack(player: dict):
    print("Vous attaquez un monstre !")
    dmg_taken = random.randint(5, 20)
    dmg_dealt = random.randint(10, 30)
    
    player['pv'] -= dmg_taken
    print(f"Le monstre vous inflige {dmg_taken} PV.")
    print(f"Vous infligez {dmg_dealt} PV au monstre.")
    print(f"PV restants : {player['pv']}")

def search(player: dict):
    print("Vous fouillez la zone...")
    found_item = random.choice(['potion', 'vieille botte', "pièce d'or", None])
    
    if found_item:
        print(f"Vous avez trouvé : {found_item}!")
        if found_item != 'vieille botte':
             player['inventory'].append(found_item)
    else:
        print("Vous n'avez rien trouvé.")

def rest(player: dict):
    heal = random.randint(10, 25)
    player['pv'] = min(100, player['pv'] + heal)
    print(f"Vous vous reposez et récupérez {heal} PV.")
    print(f"PV actuels : {player['pv']}")

if __name__ == "__main__":
    main_loop()