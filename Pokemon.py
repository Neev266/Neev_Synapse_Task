Pokedex = {
"Pikachu": ("Electric",), # ADDED a comma, so it's a tuple, not a string
"Charizard": ("Fire", "Flying"),
"Lapras": ("Water", "Ice"),
"Machamp": ("Fighting",),
"Mewtwo": ("Psychic", "Fighting"),
"Hoopa": ("Psychic", "Ghost", "Dark"),
"Lugia": ("Psychic", "Flying", "Water"),
"Squirtle": ("Water",),
"Gengar": ("Ghost", "Poison"),
"Onix": ("Rock", "Ground")
}

max_len=0
best_team=[]
best_type=set()


k=int(input("Enter the number of pokemon you need: "))
if(k>len(Pokedex)):
    print("Not enough pokemons")
    exit()


def make_teams(pokemon, k, index, typeSet, team):
    global max_len, best_team, best_type
    if(len(team)==k):
        if(len(typeSet)>max_len):
            max_len=len(typeSet)
            best_team=team[:] # or we could have used list(team)
            # we cannot use best_team = team because it will create a shallow copy and not a deep copy
            best_type=typeSet.copy()
        return
    
    if(index==len(pokemon)):
        return
    
    # We chose the pokemon
    team.append(pokemon[index])
    new_types=typeSet.union(Pokedex[pokemon[index]]) 
    make_teams(pokemon, k, index+1,new_types, team)

    #Then we remove the pokemon and move onto the next one
    team.pop()
    make_teams(pokemon, k, index+1, typeSet,team)


make_teams(list(Pokedex.keys()),k,0,set(),[])
print(f"My team is {best_team}")
print(f"All the types in my team are {best_type}")