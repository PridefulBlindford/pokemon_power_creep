"""
Author(s): Nathanael Ogden, Xander Dickens
Date: 11/27/2026
this file has the Pokemon class object that is used to store api data
"""
import requests

game_gen = {
    "red-blue": 1,
    "red-green-japan": 1,
    "red": 1,
    "blue": 1,
    "yellow": 1,
    "gold-silver": 2,
    "gold": 2,
    "silver": 2,
    "crystal": 2,
    "ruby-sapphire": 3,
    "ruby": 3,
    "sapphire": 3,
    "emerald": 3,
    "firered-leafgreen": 3,
    "firered": 3,
    "leafgreen": 3,
    "diamond-pearl": 4,
    "diamond": 4,
    "pearl": 4,
    "platinum": 4,
    "heartgold-soulsilver": 4,
    "heartgold": 4,
    "soulsilver": 4,
    "black-white": 5,
    "black": 5,
    "white": 5,
    "black-2-white-2": 5,
    "black-2": 5,
    "white-2": 5,
    "x-y": 6,
    "x": 6,
    "y": 6,
    "omega-ruby-alpha-sapphire": 6,
    "omega-ruby": 6,
    "alpha-sapphire": 6,
    "sun-moon": 7,
    "sun": 7,
    "moon": 7,
    "ultra-sun-ultra-moon": 7,
    "ultra-sun": 7,
    "ultra-moon": 7,
    "lets-go-pikachu-lets-go-eevee": 7,
    "sword-shield": 8,
    "sword": 8,
    "shield": 8,
    "the-isle-of-armor": 8,
    "the-crown-tundra": 8,
    "brilliant-diamond-shining-pearl": 8,
    "legends-arceus": 8,
    "scarlet-violet": 9,
    "scarlet": 9,
    "violet": 9,
    "the-teal-mask": 9,
    "the-indigo-disk": 9,
    "legends-za": 9,
    "mega-dimension": 9,
}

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
        #find the first game the pokemon was in, if the pokemon has a first game.
        pokemon_first_game=requests.get(data["forms"][0]["url"]).json()["version_group"]["name"]
        
        if pokemon_first_game in game_gen:
            return game_gen[pokemon_first_game]
        print("Unknown group " + str(pokemon_first_game))
        return 9

    def __str__(self):
        """
        This method converts a pokemon to json format to be stored as a dataset
        returns: string json representation of the pokemon
        """
        # TODO implement json returning for file storage
        return str(self.usable_stats)+","+str(self.bst)+","+str(self.hp)+","+str(self.attack)+","+str(self.defense)+","+str(self.special_attack)+","+str(self.special_defense)+","+str(self.speed)+","+str(self.attacking_diff)+","+str(self.num_abilities)+","+str(self.height)+","+str(self.weight)+","+str(self.num_moves_learned)+","+str(self.ability1)+","+str(self.ability2)+","+str(self.ability_hidden)+","+str(self.primary_type)+","+str(self.secondary_type)+","+str(self.gen)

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