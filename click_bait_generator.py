import random

cool_sounding_places = [
    "carnage",
    "dark park",
    "meglvic city",
    "corvus",
    "crossroads",
    "apalachian mountains",
    "sea of rage",
    "sky mines",
    "jupiter star system"
]

nouns = [
    "totem",
    "seed",
    "mob",
    "player",
    "biome",
    "village",
    "server",
    "sea",
    "potion",
    "crafting recipe",
    "snapshot",
    "kingdom",
    "stronghold",
    "block"
]

pvp_ways = [
    "axe",
    "sword",
    "spear",
    "mace",
    "bow",
    "instant cart",
    "ht cart",
    "crystal",
    "respawn anchor",
    "trident mace",
    "spear mace",
    "elytra mace",
    "potion kit",
]

servers_with_econ = [
    "bagelsmp",
    "donutsmp",
    "archmc",
    "simple survival",
    "BlossomCraft",
    "catcraft survival",
    "freshsmp",
    "skyblock",
    "OPblocks",
    "talonmc"

]

creators = [
    "Dream",
    "Flame Frags",
    "Clownpeirce",
    "itzrealme",
    "Marlowww",
    "TheobaldTheBird",
    "Daquavis",
    "swight",
    "camman18"
]

builds = [
    "farms",
    "piston doors",
    "roof types",
    "redstone builds",
    "mob farms",
    "settings",
    "window types",
    "mines",
    "totem farms",
    "raid farms"
]

monuments = [
    "pyramid",
    "end city",
    "eye of sauron",
    "beacon",
    "iron farm",
    "statue of liberty",
    "villager trading hall",
    "replica of world",
    "map of the world",
    "ender dragon xp farm",
    "orbital strike cannon",
    "technoblade monument",
    "godzilla",
    "redstone computer"
]
def I_explored_the_title():
    return "I explored the " + random.choice(cool_sounding_places) + " in minecraft"

def I_searched_for_title():
    return f"Searching for" +random.choice(nouns) + " that doesn't exist"

def I_joined():
    return "I joined a "+random.choice(pvp_ways)+" only way server..."

def top_fastest_ways_to_title():
    return "Top " + str(random.randint(2, 100)) + " " + random.choice(["fastest", "quickest", "best", "op", "crazy"]) + " ways to earn money on " + random.choice(servers_with_econ)

def destroying_title():
    return random.choice(["cooking", "destroying", "frying", "rage baiting", "embarrasing"]) + " " +random.choice(creators) + " in " +random.choice(pvp_ways) +" duels"

def must_have_builds_title():
    return str(random.randint(2, 10)) + " " + random.choice(builds) + " " + "you must have in your world"

def building_the_biggest_title():
    return "Building the " + random.choice(["best", "biggest", "greatest", "coolest", "most insane", "most massive"]) + " " + random.choice(monuments) + " in minecraft"

def I_survived_title():
    return "How I survived being hunted down by " + str(random.randint(2, 30)) + " minecraft pros with a" + " "+ random.choice(nouns)

generate_headlines = int(input("How many title do you want to generate? "))

for i in range(generate_headlines):
    headline = random.randint(0, 6)
    if headline == 0:
        print(I_explored_the_title())
    elif headline == 1:
        print(I_joined())
    elif headline == 2:
        print(must_have_builds_title())
    elif headline == 3:
        print(building_the_biggest_title())
    elif headline == 4:
        print(I_survived_title())
    elif headline == 5:
        print(must_have_builds_title())
    elif headline == 6:
        print(I_searched_for_title())
    print("-"*55)

