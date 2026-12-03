"""
Author(s): Nathanael Ogden, Xander Dickens
Date: 11/27/2026
this file has the Pokemon class object that is used to store api data
"""
import requests

class Pokemon:
    def __init__(self, index):
        """
        All API information is called in this class using the pokemon's index.
        index: str or int number representation of the pokemon's order in pokeapi
        """
        #make a request for the pokemon's data and use the requests json method to turn it into a dictionary.
        data_json = requests.get("https://pokeapi.co/api/v2/pokemon/"+str(index)+"/").json()
        
        # store variables related to base stats
        self.hp, self.attack, self.defense, self.special_attack, self.special_defense, self.speed = self.__find_base_stats(data_json)
        self.bst = self.hp + self.attack + self.defense + self.special_attack + self.special_defense + self.speed
        self.usable_stats = self.bst - min(self.attack, self.special_attack)
        self.attacking_diff = abs(self.attack - self.special_attack)
        self.height=data_json["height"]
        self.weight=data_json["weight"]
        self.num_moves_learned=len(data_json["moves"])

        # store variables related to abilities
        self.ability1, self.ability2, self.ability_hidden = self.__find_abilities(data_json)
        self.num_abilities = 3 - (self.ability1, self.ability2, self.ability_hidden).count(None)

        self.primary_type, self.secondary_type = self.__find_types(data_json)
        self.gen = self.__find_generation(data_json)    
        

    def __find_base_stats(self, data):
        """
        this finds the base stats and usable base stats, or the pokemon's base stats minus lower attacking stat.
        data: the full json representation of the pokemon, uncleaned.
        returns a list of the six base stats in order and the usable base stats
        """
        
        raw_stats=data["stats"]
        #create a list for the base stats and use a for loop to get the base stats into a list.
        pokemon_base_stats=[]
        for stat in raw_stats:
            pokemon_base_stats.append(stat["base_stat"])
        
        return pokemon_base_stats

    def __find_abilities(self, data):
        """
        this finds and returns the abilities of the pokemon
        data: the full json representation of the pokemon, uncleaned.
        returns a tuple of the three potential abilities (#1, #2, hidden), second or hidden can be null
        """

        ability1 = None
        ability2 = None
        ability_hidden = None

        for ability in data["abilities"]:
            if ability["slot"] == 1:
                ability1 = ability["ability"]["name"]
            elif ability["slot"] == 2:
                ability2 = ability["ability"]["name"]
            elif ability["slot"] == 3:
                ability_hidden = ability["ability"]["name"]
            else:
                print("something bad pls help")

        return (ability1, ability2, ability_hidden)
    def __find_types(self, data):
        """
        this finds and returns the types of the pokemon
        data: the full json representation of the pokemon, uncleaned.
        returns a tuple of the two types of the pokemon, the second can be null
        """
        type1 = data["types"][0]["type"]["name"]
        type2 = None
        if len(data["types"]) == 2:
            type2 = data["types"][1]["type"]["name"]

        return (type1, type2)


    def __find_generation(self, data):
        """
        this finds the generation number for a given pokemon
        data: the full json representation of the pokemon, uncleaned.
        returns a string representing the generation number.
        """
        pokemon_first_game=""
        #find the first game the pokemon was in, if the pokemon has a first game.
        if len(data["game_indices"])>0:
            pokemon_first_game=data["game_indices"][0]["version"]["name"].lower()
        else:
            pokemon_first_game=requests.get(data["forms"][0]["url"]).json()["version_group"]["name"]
        #based on what game this is, return the generation it is in.
        if pokemon_first_game=="red" or pokemon_first_game=="blue" or pokemon_first_game=="yellow" or pokemon_first_game=="red-blue":
            return "1"
        elif pokemon_first_game == "gold" or pokemon_first_game == "silver" or pokemon_first_game == "crystal" or pokemon_first_game=="gold-silver":
            return "2"
        elif pokemon_first_game == "ruby" or pokemon_first_game == "sapphire" or pokemon_first_game == "emerald" or pokemon_first_game == "firered" or pokemon_first_game == "leafgreen" or pokemon_first_game=="ruby-sapphire" or pokemon_first_game=="firered-leafgreen":
            return "3"
        elif pokemon_first_game=="diamond" or pokemon_first_game=="pearl" or pokemon_first_game=="platinum" or pokemon_first_game=="heartgold" or pokemon_first_game=="soulsilver" or pokemon_first_game=="diamond_pearl" or pokemon_first_game=="heartgold-soulsilver":
            return "4"
        elif pokemon_first_game=="black" or pokemon_first_game=="white" or pokemon_first_game=="black-2" or pokemon_first_game=="white-2" or pokemon_first_game=="black-white" or pokemon_first_game=="black-2-white-2":
            return "5"
        elif pokemon_first_game=="x" or pokemon_first_game=="y" or pokemon_first_game=="alpha-sapphire" or pokemon_first_game=="omega-ruby" or pokemon_first_game=="x-y" or pokemon_first_game=="omega-ruby-alpha-sapphire":
            return "6"
        elif pokemon_first_game=="sun" or pokemon_first_game=="moon" or pokemon_first_game=="ultra-sun" or pokemon_first_game=="ultra-moon" or pokemon_first_game=="sun-moon" or pokemon_first_game=="ultra-sun-ultra-moon" or pokemon_first_game=="lets-go-pikachu-lets-go-eevee":
            return "7"
        elif pokemon_first_game=="sword" or pokemon_first_game=="shield" or pokemon_first_game=="legends-arceus" or pokemon_first_game=="sword-sheild" or pokemon_first_game=="isle-of-armor" or pokemon_first_game=="the-crown-tundra" or pokemon_first_game=="brilliant-diamond-shining-pearl" or pokemon_first_game=="legends-arceus":
            return "8"
        else:
            return "9"

    def __str__(self):
        """
        This method converts a pokemon to json format to be stored as a dataset
        returns: string json representation of the pokemon
        """
        # TODO implement json returning for file storage
        return str(self.usable_stats)+","+str(self.bst)+","+str(self.hp)+","+str(self.attack)+","+str(self.defense)+","+str(self.special_attack)+","+str(self.special_defense)+","+str(self.speed)+","+str(self.attacking_diff)+","+str(self.num_abilities)+","+str(self.height)+","+str(self.weight)+","+str(self.num_moves_learned)+","+str(self.ability1)+","+str(self.ability2)+","+str(self.ability_hidden)+","+str(self.primary_type)+","+str(self.secondary_type)+","+self.gen

#helper methods
def signature_ability(name):
    """
    This method checks pokeapi to see if an ability is a signature ability,
    meaning only one pokemon possesses it.
    name: the string ability name to check
    returns True if signature, False if not
    """
    ability = requests.get("https://pokeapi.co/api/v2/ability/"+str(name)+"/").json()

    # TODO: maybe return True if all mons with this are the same evo line, like Truant for Slakoth/Slaking
    return (len(ability["pokemon"]) == 1)