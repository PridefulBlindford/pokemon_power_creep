"""
Author(s): Nathanael Ogden, Xander Dickens
Date: 11/11/2026
this file makes the training and test data files. 
"""
import pokemon
import requests

possible_types = ["normal", "fighting", "flying", "poison", "ground", "rock",
                "bug", "ghost", "steel", "fire", "water", "grass",
                "electric", "psychic", "ice", "dragon", "dark", "fairy"]

#main
def main():
    print(len(make_form_list()))
    
    
    create_pokemon_files()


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


def find_type_string(pokemon):
    """
    this finds the string of features for the different types a pokemon an have.
    pokemon: an instance of the pokemon object.
    returns a string of yes and no for whether is the pokemon is each type.
    """
    #get the list of pokemon types using the pokemon class, then the get the list of all of the possible types for a pokemon also as a list.
    
    pokemon_types=[pokemon.primary_type,pokemon.secondary_type]
    
    type_string=""
    #use a for loop to see if the type is in the list of types for the given pokemon.
    for type in possible_types:
        if pokemon_types[0]==type or pokemon_types[1]==type:
            type_string+="yes,"
        else:
            type_string+="no,"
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
    for index in indices:
        current_pokemon=requests.get("https://pokeapi.co/api/v2/pokemon/"+str(index)+"/").json()
        pokemon_stats_list[0]+=current_pokemon["stats"][0]["base_stat"]
        pokemon_stats_list[1]+=current_pokemon["stats"][1]["base_stat"]
        pokemon_stats_list[2]+=current_pokemon["stats"][2]["base_stat"]
        pokemon_stats_list[3]+=current_pokemon["stats"][3]["base_stat"]
        pokemon_stats_list[4]+=current_pokemon["stats"][4]["base_stat"]
        pokemon_stats_list[5]+=current_pokemon["stats"][5]["base_stat"]
    
    #use a for loop to divide each value by the number of pokemon
    for i in range(len(pokemon_stats_list)):
        pokemon_stats_list[i]=pokemon_stats_list[i]/len(indices)
    
    return pokemon_stats_list

def find_distance_from_mean(pokemon,stats_mean):
    """
    this finds the difference in a pokemon stats from the overall mean.
    pokemon: a pokemon object holding one pokemon
    stats_mean: a list holding the overall stats mean.
    returns a list holding the the differences between the pokemon's stats and the stat averages
    """
    #find the pokemon stats in a list, and for each value in the list, subtract the pokemon's stat by the stats average and return the new list. 
    pokemon_stats_list=[pokemon.hp,pokemon.attack,pokemon.defense,pokemon.special_attack,pokemon.special_defense,pokemon.speed]
    
    for i in range(6):
        pokemon_stats_list[i]=pokemon_stats_list[i]-stats_mean[i]
    return pokemon_stats_list

def find_num_ability_list():
    """
    this finds the number of pokemon who have each ability. 
    has no paramters
    returns a two lists where one is the names of the abilites and the other is the number of pokemon who have that ability. 
    """
    #create a list for all of the possible abilities, and a list to be returned
    num_ability_list=[]
    ability_name_list=[]
    possible_abilities=requests.get("https://pokeapi.co/api/v2/ability/?limit=374").json()["results"]
    
    for possible_ability in possible_abilities:
        current_ability=requests.get(possible_ability["url"]).json()
        
        ability_name_list.append(current_ability["name"])
        num_ability_list.append(len(current_ability["pokemon"]))
    ability_name_list.append("None")
    num_ability_list.append(991)
    return [ability_name_list,num_ability_list]
        


def create_pokemon_files():
    """
    this create the test and training data files.
    returns nothing but created files
    """
    #open the test and train files for appending, and create a line for the header of the file with the features to add to both files. 
    test_file=open("pokemon_test.txt","a")
    train_file=open("pokemon_train.txt","a")
    file_header="pokemon,effective BST,base stat total,hp,attack,defense,special attack,special defense,speed,attacking stat difference,num abilities,height,weight,num moves learned,is normal type,is fighting type,is flying type,is poison type,is ground type,is rock type,is bug type,is ghost type,is steel type,is fire type,is water type,is grass type,is electric type,is psychic type,is ice type,is dragon type,is dark type,is fairy type,num pokemon ability one,num pokemon ability two,num pokemon ability three,distance hp from mean,distance attack from mean,distance defense from mean,distance special attack from mean,distance special defense from mean,distance speed from mean,distance base stats from mean,generation\n"
    test_file.write(file_header)
    train_file.write(file_header)
    #find all the indices of the forms of the pokemon.
    indices=make_form_list()
    #create a list for the number of pokemon for each ability and a list of the possible pokemon ability names.
    pokemon_ability_list=find_num_ability_list()
    #use a for loop to go through each index and create a pokemon object using that index. 
    for index in indices:
        current_pokemon=pokemon.Pokemon(index)
        #create a string of the current line and set it equal to the index instance. 
        current_line=str(index)+","
        #split up the string version of the pokemon object into a list so that the last three things are omitted form the line, and add each value using a for loop.
        pokemon_string_list=current_pokemon.__str__().split(",")
        
        for i in range(len(pokemon_string_list)-6):
            current_line=current_line+str(pokemon_string_list[i])+","
        #find the generation to be added to the end of the string, then add the type string . 
        current_pokemon_generation=current_pokemon.gen
        current_line=current_line+find_type_string(current_pokemon)
        current_line=current_line+str(pokemon_ability_list[1][pokemon_ability_list[0].index(str(current_pokemon.ability1))])+","+str(pokemon_ability_list[1][pokemon_ability_list[0].index(str(current_pokemon.ability2))])+","+str(pokemon_ability_list[1][pokemon_ability_list[0].index(str(current_pokemon.ability_hidden))])+","
        #find the distance for each stat form the mean using the mean stats generated from the whole list. 
        stats_distance_mean=find_distance_from_mean(current_pokemon,[71.65514469453376, 82.4782958199357, 76.26045016077171, 74.87540192926045, 73.77331189710611, 70.7596463022508])
        #add each value in the list to the string for the current line.
        for j in range(len(stats_distance_mean)):
            current_line=current_line+str(stats_distance_mean[j])+","
        current_line=current_line+str(sum(stats_distance_mean))+","
        #add the generation to the end of the line and write it to the test file if it is divisble by five and otherwise add it to the train file.
        current_line=current_line+str(current_pokemon_generation)+"\n"
        
        if index%5==4:
            test_file.write(current_line)
        else:
            train_file.write(current_line)
    
    return


#run the main function
if __name__ == "__main__":
    main()

