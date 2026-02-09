from tkinter import *
import random

def start_game():
    global game_win  
    welcome_window.destroy()  # Fermer la fenêtre d'accueil
    
    game_win = Tk()  # Créer une nouvelle fenêtre pour le jeu
    game_win.title("X - O Game")
    
    global players, player, label, game_btns
    players = ["X", "O"]
    player = random.choice(players)

    label = Label(game_win, text=(player + " Your turn"), font=('consolas', 40))
    label.pack(side="top")

    restart_btn = Button(game_win, text="Restart", font=('consolas', 20), command=start_new_game)
    restart_btn.pack(side="top")

    btns_frame = Frame(game_win)
    btns_frame.pack()

    game_btns = [[None, None, None], [None, None, None], [None, None, None]]

    for row in range(3):
        for col in range(3):
            game_btns[row][col] = Button(
                btns_frame, text="", font=("consolas", 50), width=4, height=1,
                command=lambda row=row, col=col: next_turn(row, col)
            )
            game_btns[row][col].grid(row=row, column=col)

#---------------------------------------------------------------------------------------------------- Explication
# global game_win: Déclare game_win comme une variable globale pour qu'elle puisse être utilisée dans d'autres fonctions.

# welcome_window.destroy(): Ferme la fenêtre d'accueil.

# game_win = Tk(): Crée une nouvelle fenêtre pour le jeu.

# game_win.title("X - O Game"): Définit le titre de la fenêtre du jeu.

# players = ["X", "O"]: Initialise la liste des joueurs.

# player = random.choice(players): Choisit aléatoirement le joueur qui commence.

# label = Label(...): Crée un label pour afficher à qui est le tour.

# restart_btn = Button(...): Crée un bouton pour redémarrer le jeu.

# btns_frame = Frame(game_win): Crée un cadre pour contenir les boutons du jeu.

# game_btns = [[None, None, None], [None, None, None], [None, None, None]]: Initialise une liste 2D pour stocker les boutons du jeu.

# La boucle for crée les boutons pour chaque case du morpion et les place dans la grille.
#----------------------------------------------------------------------------------------------------

def next_turn(row, col):
    global player
    if game_btns[row][col]['text'] == "" and check_winner() == False:
        game_btns[row][col]['text'] = player
        
        if check_winner() == False:
            player = players[1] if player == players[0] else players[0]
            label.config(text=(player + " Your turn"))
        elif check_winner() == True:
            label.config(text=(player + " wins!"))
        elif check_winner() == "tie":
            label.config(text="Tie, No Winner!")

#----------------------------------------------------------------------------------------------------
# global player: Déclare player comme une variable globale.

# if game_btns[row][col]['text'] == "" and check_winner() == False: Vérifie si la case est vide et s'il n'y a pas encore de gagnant.

# game_btns[row][col]['text'] = player: Met le symbole du joueur dans la case.

# if check_winner() == False: Si personne n'a gagné, change le tour au joueur suivant.

# elif check_winner() == True: Si un joueur a gagné, affiche un message de victoire.

# elif check_winner() == "tie": Si c'est un match nul, affiche un message de match nul.
#----------------------------------------------------------------------------------------------------

def check_winner():
    for row in range(3):
        if game_btns[row][0]['text'] == game_btns[row][1]['text'] == game_btns[row][2]['text'] != "":
            game_btns[row][0].config(bg="cyan")
            game_btns[row][1].config(bg="cyan")
            game_btns[row][2].config(bg="cyan")
            return True
    for col in range(3):
        if game_btns[0][col]['text'] == game_btns[1][col]['text'] == game_btns[2][col]['text'] != "":
            game_btns[0][col].config(bg="cyan")
            game_btns[1][col].config(bg="cyan")
            game_btns[2][col].config(bg="cyan")
            return True
    if game_btns[0][0]['text'] == game_btns[1][1]['text'] == game_btns[2][2]['text'] != "":
        game_btns[0][0].config(bg="cyan")
        game_btns[1][1].config(bg="cyan")
        game_btns[2][2].config(bg="cyan")
        return True
    if game_btns[0][2]['text'] == game_btns[1][1]['text'] == game_btns[2][0]['text'] != "":
        game_btns[0][2].config(bg="cyan")
        game_btns[1][1].config(bg="cyan")
        game_btns[2][0].config(bg="cyan")
        return True
    if all(game_btns[row][col]['text'] != "" for row in range(3) for col in range(3)):
        for row in range(3) :
            for col in range(3):
                game_btns[row][col].config(bg = 'red')
        return "tie"
    return False

#----------------------------------------------------------------------------------------------------
# Vérifie les lignes, colonnes et diagonales pour voir si un joueur a gagné.

# Si toutes les cases sont remplies et qu'il n'y a pas de gagnant, retourne "tie" pour indiquer un match nul.

# Sinon, retourne False.
#----------------------------------------------------------------------------------------------------

def start_new_game():
    global player
    player = random.choice(players)
    label.config(text=(player + " " + "Your turn"))
    for row in range(3):
        for col in range(3):
            game_btns[row][col].config(text="", bg="#F0F0F0")

#----------------------------------------------------------------------------------------------------
# global player: Déclare player comme une variable globale.

# player = random.choice(players): Choisit aléatoirement le joueur qui commence.

# label.config(...): Met à jour le label pour afficher à qui est le tour.

# La boucle for réinitialise tous les boutons du jeu.
#----------------------------------------------------------------------------------------------------

# --- Fenêtre d'accueil ---

welcome_window = Tk()
welcome_window.title("Bienvenue !")

welcome_label = Label(welcome_window, text="Bienvenue au jeu X-O !", font=("consolas", 20))
welcome_label.pack(pady=20)

start_button = Button(welcome_window, text="Commencer", font=("consolas", 20), command=start_game)
start_button.pack(pady=20)

welcome_window.mainloop()
