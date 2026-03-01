from pyscript import document

def show_players(event=None):
    players = [ #List
             "Agudo", "Alaiza", "Al Hazmi", "Banaag", "Barcelona", "Brion",
        "Buo", "Castro", "Cruz", "Del Prado", "Entrada", "Fransisco",
        "Gavina", "Goyenechea", "Guevarra", "Haberia", "Janayan", "Libutan",
        "Lubo", "Manuel", "Mariposque", "Pagtalunan", "Reyes", "Singh",
        "Subaan", "Tan", "Vargas", "Zaldivar"
    ] #We will loop this

    output = document.getElementById("players_output")
    output.innerText = "" #This removes anything already written there before adding new text
#Loops are used to repeatedly execute a block of code until certain condition is met
#i - iterating var
#range creates a sequence of numbers
    for i in range(len(players)):
#for - keyword
#in - kw for checking if something exist inside your seq/data
        #Number of list will start at 1 instead of 0
        output.innerText += f"{i+1}) {players[i]}\n" #/n moves it to a new line