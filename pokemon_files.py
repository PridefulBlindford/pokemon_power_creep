"""
Author(s): Nathanael Ogden, Xander Dickens
Date: 11/11/2026
this file makes the training and test data files. 
"""
import requests

#main
def main():
    print(len(make_form_list()))


#helper functions
def make_form_list():
    """
    this finds every pokemon form we want to use as data
    returns a list of integer indices corresponding to the pokemon to use
    """
    raw_data = requests.get("https://pokeapi.co/api/v2/pokemon/?limit=1600").json()["results"]
    indices = []
    cut_phrases = ["-gmax", "alcremie-", "unown-", "-east", "spiky-eared", "deerling-", "sawsbuck-", 
                   "genesect-", "keldeo-", "vivillon-", "-yellow", "-orange", "-blue", "-white", "furfrou-", 
                   "xerneas-", "pikachu-", "-battle-bond", "-ash", "-totem", "-green", "-indigo", 
                   "-violet", "-busted", "-original", "mothim-", "scatterbug-", "spewpa-", "rockruff-", 
                   "eevee-", "cramorant-", "toxtricity-", "-antique", "morpeko-", "-dada", "-three", 
                   "-droopy", "-stretchy", "gimmighoul", "koraidon-", "miraidon-", "-artisan", "-masterpiece"]

    i = 0
    for pkmn in raw_data:
        i += 1
        # only cut once we get to alternate forms to preserve the original pokemon
        if i > 1025 and any(phrase in pkmn["name"] for phrase in cut_phrases):
            continue
        # locate just the integer number
        indices.append(int(pkmn["url"].split("/")[-2]))

    # currently 1244 results as of 11/27
    return indices


def find_type_string(pokemon_id):
    """
    this finds the string of features for the different types a pokemon an have.
    pokemon_id: a string representing the id of the pokemon
    returns a string of yes and no for whether is the pokemon is each type.
    """
    #get the pokemon data and make a list of the pokemon's type, then the get the list of all of the possible types for a pokemon also as a list.
    pokemon=requests.get("https://pokeapi.co/api/v2/pokemon/"+pokemon_id+"/")
    pokemon_data=pokemon.json()
    pokemon_primary_type=pokemon_data["types"][0]["type"]["name"]
    if len(pokemon_data["types"])>1:
        pokemon_secondary_type=pokemon_data["types"][1]["type"]["name"]
    else:
        pokemon_secondary_type=""
    pokemon_types=[pokemon_primary_type,pokemon_secondary_type]
    possible_pokemon_types=requests.get("https://pokeapi.co/api/v2/type/").json()["results"]
    type_string=" "
    #use a for loop to see if the type is in the list of types for the given pokemon.
    for i in range(len(possible_pokemon_types)):
        if possible_pokemon_types[i]["name"]==pokemon_types[0] or possible_pokemon_types[i]["name"]==pokemon_types[1]:
            if i==0:
                type_string=type_string+"yes,"
            else:
                type_string=type_string+"yes,"
        else:
            if i==0:
                type_string=type_string+"no,"
            else:
                type_string=type_string+"no,"
    return type_string

def find_stats_mean(indices):
    """
    this calculates the average stat amongst all pokemon in an inputted list
    indices: the pokeapi indices of all pokemon to average
    returns a list of the six averaged stats
    """
    #create a list for the value of each stat
    pokemon_stats_list=[0,0,0,0,0,0]
    #use a for loop to get the total for each stat.
<<<<<<< HEAD
    for i in range(1351):
        #get all the pokemon, with the normal i if it is 1025 or less and the difference between i and 1025 with 10000 added on for these pokemon ids. 
        if i<=1024:
            pokemon=requests.get("https://pokeapi.co/api/v2/pokemon/"+str(i+1)+"/")
        else:
            pokemon=requests.get("https://pokeapi.co/api/v2/pokemon/"+str(10000+i-1024)+"/")
=======
    for index in indices:
        pokemon=requests.get("https://pokeapi.co/api/v2/pokemon/"+str(index)+"/").json()["stats"]
>>>>>>> 6ca6b5a8983a584a7725ce1bd43190021b9ab72b
        for j in range(len(pokemon_stats_list)):
            pokemon_stats_list[j]+=pokemon[j]["base_stat"]
    
    #use a for loop to divide each value by the number of pokemon
    for i in range(len(pokemon_stats_list)):
        pokemon_stats_list[i]=pokemon_stats_list[i]/len(indices)
    
    return pokemon_stats_list


def create_pokemon_files():
    """
    this create the test and training data files.
    returns nothing but created files
    """
    test_file=open("pokemon_test.txt","a")
    train_file=open("pokemon_train.txt","a")
    file_header="pokemon,effective BST,is normal type,is fighting type,is flying type,is poison type,is ground type,is rock type,is bug type,is ghost type,is steel type,is fire type,is water type,is grass type,is electric type,is psychic type,is ice type,is dragon type,is dark type,is fairy type,attacking stat difference,speed,ability one,ability two,ability three,base stat total,attack,special attack,defense,special defense,hp"
    return

<<<<<<< HEAD
print(requests.get("https://pokeapi.co/api/v2/pokemon/").json())
=======
#run the main function
if __name__ == "__main__":
    main()
>>>>>>> 6ca6b5a8983a584a7725ce1bd43190021b9ab72b
