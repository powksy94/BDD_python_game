from .game import play, create_team, display_ranking
from .models.db_collections import characters, seed_db
from .utils.utils import display_menu, get_choices

seed_db()

while True:
    display_menu()
    choice = get_choices(3)
    if choice == 1:
        player_name = input("Ton nom : ")
        team = create_team(characters.find())
        play(player_name, team)
    elif choice == 2:
        display_ranking()
    elif choice == 3:
        print("Au revoir ! signed by Valerie Giscard d'Estaint")
        break
