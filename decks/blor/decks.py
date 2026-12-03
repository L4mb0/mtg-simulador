"""Deck lists: EDHREC average deck (13/11/2026) and one fixed package per playstyle on a shared core."""
from cards import C

LANDS = ["Forest"] * 27 + ["Boseiju, Who Endures", "Nykthos, Shrine to Nyx", "Reliquary Tower", "Rogue's Passage",
                           "War Room", "Witch's Clinic", "Yavimaya, Cradle of Growth"]

EDHREC = LANDS + [
    "Birds of Paradise", "Bugenhagen, Wise Elder", "Delighted Halfling", "Elvish Mystic", "Eternal Witness",
    "Fanatic of Rhonas", "Forgotten Ancient", "Frenzied Baloth", "Fyndhorn Elves", "Llanowar Elves",
    "Sakura-Tribe Elder", "Silent Arbiter", "Spore Frog", "Tajuru Preserver", "Toski, Bearer of Secrets",
    "Archdruid's Charm", "Beast Within", "Berserk", "Fog", "Gift of the Viper", "Hunter's Insight", "Krosan Grip",
    "Nature's Claim", "Ram Through", "Return of the Wildspeaker",
    "Bridgeworks Battle", "Cultivate", "Epic Fight", "Harmonize", "Kodama's Reach", "Nature's Lore",
    "Rampant Growth", "Rishkar's Expertise", "Three Visits",
    "Arcane Signet", "Basilisk Collar", "Blackblade Reforged", "Buster Sword", "Commander's Plate",
    "Emerald Medallion", "Fireshrieker", "Genji Glove", "Inquisitor's Flail", "Necklace of Girion",
    "Pariah's Shield", "Power Fist", "Shadowspear", "Sol Ring", "Staff of Titania", "The Earth Crystal",
    "Ancestral Mask", "Bear Umbra", "Blanchwood Armor", "Colossification", "Hydra's Growth", "Keen Sense",
    "Kenrith's Transformation", "Level Up", "Lion Umbra", "Snake Umbra", "Strong Back",
    "Blank",          # Super State: not found in Gatherer, left as an empty slot
    "Unnatural Growth", "Utopia Sprawl", "Wild Growth",
]

CORE = LANDS + [
    # ramp (16)
    "Birds of Paradise", "Delighted Halfling", "Elvish Mystic", "Fanatic of Rhonas", "Fyndhorn Elves",
    "Llanowar Elves", "Sakura-Tribe Elder", "Sol Ring", "Arcane Signet", "Wild Growth", "Utopia Sprawl",
    "Nature's Lore", "Three Visits", "Rampant Growth", "Cultivate", "Kodama's Reach",
    # interaction (8)
    "Archdruid's Charm", "Beast Within", "Krosan Grip", "Nature's Claim", "Ram Through", "Heroic Intervention",
    "Bridgeworks Battle", "Kenrith's Transformation",
    # cards (4)
    "Rishkar's Expertise", "Return of the Wildspeaker", "Harmonize", "Hunter's Insight",
    # defense (3)
    "Silent Arbiter", "Tajuru Preserver", "Spore Frog",
]

STYLES = {
    "Auras + enchantress": [
        "Blanchwood Armor", "Strong Back", "Level Up", "Ancestral Mask", "Bear Umbra", "Lion Umbra", "Snake Umbra",
        "Spider Umbra", "Rancor", "Hydra's Growth", "Colossification", "Indomitable Might", "Keen Sense",
        "Sixth Sense", "Crystalline Armor", "Curse of Predation", "Unnatural Growth", "Hardened Scales",
        "Eidolon of Blossoms", "Setessan Champion", "Verduran Enchantress", "Argothian Enchantress",
        "Enchantress's Presence", "Sanctum Weaver", "Pia, Aether Ascetic", "Season of Growth", "Garruk's Uprising",
        "Colossal Majesty", "Berserk", "Gift of the Viper", "Eternal Witness", "Fog", "Moment's Peace",
        "Toski, Bearer of Secrets"],
    "Equipos": [
        "Blackblade Reforged", "Staff of Titania", "Commander's Plate", "Shadowspear", "Basilisk Collar",
        "Fireshrieker", "Leyline Axe", "Genji Glove", "Inquisitor's Flail", "Power Fist", "Buster Sword",
        "Bone Sabres", "Colossus Hammer", "Sword of Feast and Famine", "Sword of Fire and Ice",
        "Sword of Truth and Justice", "Sword of Hearth and Home", "Sword of the Animist", "Pariah's Shield",
        "Mask of Memory", "Umezawa's Jitte", "Loxodon Warhammer", "Thran Power Suit", "Swiftfoot Boots",
        "Lightning Greaves", "Assault Suit", "Belt of Giant Strength", "Strong Back", "Colossal Majesty",
        "Toski, Bearer of Secrets", "Ohran Frostfang", "Berserk", "Fog", "Eternal Witness"],
    "Mixto (auras + equipos)": [
        "Blanchwood Armor", "Strong Back", "Level Up", "Ancestral Mask", "Bear Umbra", "Lion Umbra", "Snake Umbra",
        "Hydra's Growth", "Colossification", "Keen Sense", "Unnatural Growth", "Blackblade Reforged",
        "Staff of Titania", "Commander's Plate", "Shadowspear", "Basilisk Collar", "Fireshrieker", "Genji Glove",
        "Inquisitor's Flail", "Power Fist", "Buster Sword", "Pariah's Shield", "Necklace of Girion",
        "Emerald Medallion", "The Earth Crystal", "Berserk", "Gift of the Viper", "Epic Fight",
        "Toski, Bearer of Secrets", "Forgotten Ancient", "Frenzied Baloth", "Bugenhagen, Wise Elder", "Fog",
        "Eternal Witness"],
    "Contadores +1/+1": [
        "Hydra's Growth", "Level Up", "Hardened Scales", "Branching Evolution", "The Earth Crystal",
        "Kami of Whispered Hopes", "Forgotten Ancient", "Necklace of Girion", "Power Fist", "Bone Sabres",
        "Sword of Truth and Justice", "Curse of Predation", "Gift of the Viper", "Snakeskin Veil", "Stony Strength",
        "Inscription of Abundance", "Tarrian's Soulcleaver", "Evolution Sage", "Blanchwood Armor", "Strong Back",
        "Lion Umbra", "Bear Umbra", "Snake Umbra", "Blackblade Reforged", "Shadowspear", "Fireshrieker",
        "Colossal Majesty", "Toski, Bearer of Secrets", "Berserk", "Unnatural Growth", "Fog", "Eternal Witness",
        "Keen Sense", "Inquisitor's Flail"],
    "Trucos (pump instantáneo)": [
        "Berserk", "Become Immense", "Primal Bellow", "Giant Growth", "Invigorate", "Might of Old Krosa",
        "Tyvar's Stand", "Overprotect", "Vines of Vastwood", "Blossoming Defense", "Snakeskin Veil", "Epic Fight",
        "Primal Might", "Inscription of Abundance", "Gift of the Viper", "Stony Strength", "Season of Growth",
        "Toski, Bearer of Secrets", "Ohran Frostfang", "Keen Sense", "Snake Umbra", "Sixth Sense", "Shadowspear",
        "Fireshrieker", "Inquisitor's Flail", "Rancor", "Blanchwood Armor", "Colossal Majesty", "Fog",
        "Moment's Peace", "Eternal Witness", "Garruk's Uprising", "Leyline Axe", "Unnatural Growth"],
    "Veneno (infect)": [
        "Grafted Exoskeleton", "Triumph of the Hordes", "Fynn, the Fangbearer", "Basilisk Collar",
        "Gift of the Viper", "Ohran Frostfang", "Sword of Truth and Justice", "Evolution Sage", "Fireshrieker",
        "Leyline Axe", "Genji Glove", "Inquisitor's Flail", "Blanchwood Armor", "Strong Back", "Bear Umbra",
        "Lion Umbra", "Snake Umbra", "Hydra's Growth", "Level Up", "Blackblade Reforged", "Staff of Titania",
        "Berserk", "Keen Sense", "Toski, Bearer of Secrets", "Colossal Majesty", "Unnatural Growth", "Fog",
        "Eternal Witness", "Power Fist", "Commander's Plate", "Swiftfoot Boots", "Shadowspear", "Hardened Scales",
        "Snakeskin Veil"],
    "Doble golpe y duplicar": [
        "Fireshrieker", "Leyline Axe", "Genji Glove", "Inquisitor's Flail", "Berserk", "Unnatural Growth",
        "Epic Fight", "Blanchwood Armor", "Crystalline Armor", "Blackblade Reforged", "Staff of Titania",
        "Strong Back", "Bear Umbra", "Lion Umbra", "Snake Umbra", "Ancestral Mask", "Colossification",
        "Colossus Hammer", "Hydra's Growth", "Level Up", "Swiftfoot Boots", "Lightning Greaves",
        "Commander's Plate", "Shadowspear", "Basilisk Collar", "Pariah's Shield", "Keen Sense",
        "Toski, Bearer of Secrets", "Colossal Majesty", "Fog", "Eternal Witness", "Rancor", "Indomitable Might",
        "Thran Power Suit"],
}

DECKS = {"Promedio EDHREC": EDHREC}
for k, v in STYLES.items():
    DECKS[k] = CORE + v


def check():
    for k, d in DECKS.items():
        bad = [c for c in d if c not in C]
        dup = {c for c in d if d.count(c) > 1 and c != "Forest"}
        print(f"{k:28s} {len(d):3d} cartas", "FALTAN:" if bad else "", bad, "DUP:" if dup else "", dup or "")


if __name__ == "__main__":
    check()

def swap_many(deck, outs, ins):
    d = list(deck)
    for o, i in zip(outs, ins):
        d[d.index(o)] = i
    return d


R1_OUT = ["Pariah's Shield", "Frenzied Baloth", "Epic Fight", "Gift of the Viper", "Shadowspear",
          "Emerald Medallion", "Eternal Witness", "Fog"]
R1_IN = ["Bone Sabres", "Crystalline Armor", "Belt of Giant Strength", "Indomitable Might", "Leyline Axe",
         "Sword of Truth and Justice", "Sylvan Library", "Sword of Fire and Ice"]
DECKS["Ruta 1 (8 cambios)"] = swap_many(DECKS["Mixto (auras + equipos)"], R1_OUT, R1_IN)

BLOR_10 = swap_many(DECKS["Ruta 1 (8 cambios)"], ["Colossification"], ["Overgrowth"])
DECKS["Blor 1.0"] = BLOR_10

ECO_OUT = ["Nykthos, Shrine to Nyx", "Boseiju, Who Endures", "Yavimaya, Cradle of Growth", "Buster Sword",
           "Commander's Plate", "Sword of Truth and Justice", "Sylvan Library", "Delighted Halfling",
           "Sword of Fire and Ice", "The Earth Crystal", "Bear Umbra"]
ECO_IN = ["Forest", "Forest", "Forest", "Sixth Sense", "Rancor", "Colossus Hammer", "Skyshroud Claim",
          "Drover of the Mighty", "Curse of Predation", "Hardened Scales", "Spider Umbra"]
DECKS["Blor 1.0 económica"] = swap_many(BLOR_10, ECO_OUT, ECO_IN)

RAP_OUT = ["Ram Through", "Bridgeworks Battle", "Kenrith's Transformation", "Spore Frog", "Silent Arbiter",
           "The Earth Crystal", "Toski, Bearer of Secrets"]
RAP_IN = ["Arbor Elf", "Colossus Hammer", "Rancor", "Sixth Sense", "Explore", "Mask of Memory", "Thought Vessel"]
DECKS["Rápida B2"] = swap_many(BLOR_10, RAP_OUT, RAP_IN)
RAP3_OUT = ["Sword of Fire and Ice", "Forest", "Sakura-Tribe Elder"]
RAP3_IN = ["The One Ring", "Ancient Tomb", "Chrome Mox"]
DECKS["Rápida B3"] = swap_many(DECKS["Rápida B2"], RAP3_OUT, RAP3_IN)

RAPE_OUT = ["Ram Through", "Bridgeworks Battle", "Kenrith's Transformation", "Spore Frog", "Silent Arbiter",
            "Hardened Scales", "Toski, Bearer of Secrets"]
RAPE_IN = ["Arbor Elf", "Explore", "Mask of Memory", "Thought Vessel", "Emerald Medallion", "Avarice Amulet",
           "Garruk, Primal Hunter"]
DECKS["Rápida económica"] = swap_many(DECKS["Blor 1.0 económica"], RAPE_OUT, RAPE_IN)

DEF_OUT = ["Rancor", "Sixth Sense", "Thought Vessel"]
DEF_IN = ["Shadowspear", "Long-Lost Lances", "Moment's Peace"]
DECKS["Rápida defensiva"] = swap_many(DECKS["Rápida B2"], DEF_OUT, DEF_IN)

V11_OUT = ["Sixth Sense", "Thought Vessel", "Explore", "Mask of Memory", "Arbor Elf"]
V11_IN = ["Short Bow", "Long-Lost Lances", "Avarice Amulet", "Tarrian's Soulcleaver", "Silent Arbiter"]
DECKS["Blor 1.1 (vigilancia)"] = swap_many(DECKS["Rápida B2"], V11_OUT, V11_IN)
DECKS["Blor 1.1 económica"] = swap_many(DECKS["Rápida económica"], V11_OUT,
                                        ["Short Bow", "Long-Lost Lances", "Moment's Peace", "Tarrian's Soulcleaver", "Silent Arbiter"])

# 15/11 (Juan aprobó): Pariah's Shield por Krosan Grip y Allosaurus Shepherd por Colossus Hammer
DECKS["Blor 1.2"] = swap_many(DECKS["Blor 1.1 (vigilancia)"], ["Forest"], ["Dryad Arbor"])
DECKS["Blor 1.3"] = swap_many(DECKS["Blor 1.2"], ["Krosan Grip", "Colossus Hammer"], ["Pariah's Shield", "Allosaurus Shepherd"])

# 15/11 (Juan aprobó): Talon Gates of Madara por un Forest
DECKS["Blor 1.4"] = swap_many(DECKS["Blor 1.3"], ["Forest"], ["Talon Gates of Madara"])

# 15/11 (Juan aprobó): Primal Bellow por Tajuru Preserver (Tajuru al sideboard para mesas de edictos)
DECKS["Blor 1.5"] = swap_many(DECKS["Blor 1.4"], ["Tajuru Preserver"], ["Primal Bellow"])

# 15/11 (Juan aprobó): Ohran Frostfang (suya) por Sword of Truth and Justice
DECKS["Blor 1.6"] = swap_many(DECKS["Blor 1.5"], ["Sword of Truth and Justice"], ["Ohran Frostfang"])

# 24/11 (Juan aprobó): Lotus Bloom (suya) por Snake Umbra. Orientada a B2, sin Game Changers
DECKS["Blor 1.7"] = swap_many(DECKS["Blor 1.6"], ["Snake Umbra"], ["Lotus Bloom"])

# 25/11 (Juan aprobó): candidatas de EDHREC + paquete anterior. +5,0 en B2 y +3,8 en B3 (15.000 partidas, semillas nuevas)
DECKS["Blor 1.8"] = swap_many(DECKS["Blor 1.7"],
    ["Sword of Fire and Ice", "Heroic Intervention", "Forest", "Long-Lost Lances", "Inquisitor's Flail",
     "Archdruid's Charm", "Allosaurus Shepherd"],
    ["Sword of Truth and Justice", "Skyshroud Claim", "Castle Garenbrig", "Super State", "Court of Garenbrig",
     "Obscuring Haze", "Thickest in the Thicket"])

# 25/11: versión física provisional (Juan): solo cartas que Juan tiene libres hoy (no las de otros mazos).
# Parte de la 1.8; lo que falta se cubre con cartas propias (sueltas, banca, ManaBox y bulk) y Forests.
BLOR_PROPIAS_18 = ["Arcane Signet", "Cultivate", "Delighted Halfling", "Elvish Mystic", "Llanowar Elves", "Overgrowth",
    "Sakura-Tribe Elder", "Sol Ring", "Three Visits", "Wild Growth", "Rancor", "Lotus Bloom", "Blackblade Reforged",
    "Genji Glove", "Leyline Axe", "Ohran Frostfang", "Unnatural Growth", "Pariah's Shield", "Silent Arbiter",
    "Tarrian's Soulcleaver", "Return of the Wildspeaker", "Sylvan Library", "Sword of Truth and Justice",
    "Blanchwood Armor"]
BLOR_RELLENO_FISICA = [
    # maná (10)
    "Elvish Rejuvenator", "Fertilid", "Far Wanderings", "Drover of the Mighty", "Elfhame Druid", "Gemhide Sliver",
    "Goobbue Gardener", "Mind Stone", "Thought Vessel", "Coalition Relic",
    # voltron (14)
    "Gaea's Embrace", "Silken Strength", "Cultist's Staff", "Spider-Suit", "Colossus Hammer", "Gavel of the Righteous",
    "Conqueror's Flail", "Shadowspear", "Swiftfoot Boots", "The Earth Crystal", "World War Hulk", "Long-Lost Lances",
    "Heroic Intervention", "Skullclamp",
    # contadores y trucos (8)
    "Efflorescence", "Stony Strength", "Satyr Grovedancer", "Pollenbright Druid", "Wild Onslaught",
    "Implement of Ferocity", "Bestow Greatness", "Mammoth Growth",
    # respuestas (5)
    "Thrashing Brontodon", "Prey Upon", "Rabid Bite", "Run Over", "Root Snare",
    # robo y cuerpos (4)
    "Adventurous Impulse", "Tanglespan Lookout", "Zopandrel, Hunger Dominus", "Hexhaven Invigorator",
]
DECKS["Blor física 0"] = BLOR_PROPIAS_18 + BLOR_RELLENO_FISICA + ["Forest"] * 34
assert len(DECKS["Blor física 0"]) == 99, len(DECKS["Blor física 0"])
# Primera limpieza (25/11): +2,2 ±0,5 en B2 y +0,4 en B3 sobre la física 0 (10.000 partidas, semillas nuevas)
DECKS["Blor física"] = swap_many(DECKS["Blor física 0"],
    ["Root Snare", "Cultist's Staff", "Swiftfoot Boots", "Spider-Suit"],
    ["Flourishing Strike", "Toski, Bearer of Secrets", "Moss Diamond", "Oasis Gardener"])

# 25/11 (Juan): Far Wanderings ya no está; tierras libres: 17 Forest, Command Tower, Path of Ancestry, Study Hall y
# Access Tunnel (21). Los 14 cupos que quedan van a las cartas propias que sobraban. Worldslayer queda fuera
# (destruye todas las tierras rivales: destrucción masiva de tierras, fuera de B2/B3).
BLOR_RELLENO_2 = ["Root Snare", "Cultist's Staff", "Swiftfoot Boots", "Spider-Suit", "Millikin", "Chromatic Lantern",
    "Potioner's Trove", "Expedition Map", "Bloom Hulk", "Colossal Dreadmaw", "Fynn, the Fangbearer",
    "Helm of Awakening", "Ancient Brontodon", "Emergent Growth"]
_f = [c for c in DECKS["Blor física"] if c not in ("Forest", "Far Wanderings")]
DECKS["Blor física 2"] = _f + BLOR_RELLENO_2 + ["Forest"] * 17 + ["Command Tower", "Path of Ancestry", "Study Hall", "Access Tunnel"]
assert len(DECKS["Blor física 2"]) == 99, len(DECKS["Blor física 2"])
# Medido (25/11, semillas nuevas, 10.000 partidas): física 2 = B2 9,6%, B3 2,8%. Con 13 Forest más por las 13
# cartas más flojas: +10,6 en B2, +3,2 en B3. Con eso y el paso 1 (8 cartas, USD 8,94): +21,4 en B2, +6,2 en B3.

# 25/11 (Juan): eran 16 Forest + Roiling Canopy (21 tierras). Con 13 Forest comprados por las 13 cartas más flojas
# del relleno quedan 34 tierras (29 Forest). Helm of Awakening sale (acelera también a los rivales).
_f3 = list(DECKS["Blor física 2"]); _f3.remove("Forest"); _f3.append("Roiling Canopy")
DECKS["Blor física 3"] = _f3
DECKS["Blor física 3 + 13 Forest"] = swap_many(_f3,
    ["Helm of Awakening", "Heroic Intervention", "Cultist's Staff", "Spider-Suit", "Swiftfoot Boots", "Fynn, the Fangbearer",
     "Chromatic Lantern", "Gemhide Sliver", "Expedition Map", "Bloom Hulk", "Ancient Brontodon", "Run Over", "Root Snare"],
    ["Forest"] * 13)
# Medido (25/11, semillas nuevas, 10.000): física 3 + 13 Forest = B2 20,4%, B3 5,6%, goldfish T10,3. Cambiar Study Hall,
# Access Tunnel, Path of Ancestry y Roiling Canopy por Forest: 0. Helm of Awakening por Mind Stone −0,5, por Millikin −0,9.
# 25/11 (Juan, armada en físico): se quedaron Heroic Intervention, Gemhide Sliver y Run Over, y Helm of Awakening va en el
# cupo de Far Wanderings, en lugar de Millikin, Potioner's Trove, Colossal Dreadmaw y Emergent Growth. Todo temporal.
DECKS["Blor física armada"] = swap_many(DECKS["Blor física 3 + 13 Forest"],
    ["Millikin", "Potioner's Trove", "Colossal Dreadmaw", "Emergent Growth"],
    ["Heroic Intervention", "Gemhide Sliver", "Run Over", "Helm of Awakening"])

# Blor 1.9 (29/11, aprobada por Juan): Yavimaya fuera (en mono-verde solo hace Forest a las tierras utilitarias; ~0), un Forest en su lugar.
DECKS["Blor 1.9"] = swap_many(DECKS["Blor 1.8"], ["Yavimaya, Cradle of Growth"], ["Forest"])

# Plan por fases de la física armada hacia 1.8 (27/11). Cada paso parte del anterior.
# 27/11 (aprobado por Juan): 3 cartas verdes que salieron de Gorma entran gratis a la física.
DECKS["Blor física + Gorma"] = swap_many(DECKS["Blor física armada"],
    ["Elfhame Druid", "Tanglespan Lookout", "Run Over"],
    ["Twitching Doll", "Selvala, Heart of the Wilds", "Traverse the Outlands"])
# Plan v2 (27/11, Juan: "el primer paso enfocado en card draw"). Mismos ins/outs que el plan del 27/11,
# reordenados: el robo va primero. El paso 8 = Blor 1.9 (1.8 sin Yavimaya).
# 27/11 noche (Juan): Buster Sword (suya) por Helm of Awakening y Hydra's Growth (encontrada) por Efflorescence.
DECKS["Blor física 27/11"] = swap_many(DECKS["Blor física + Gorma"],
    ["Helm of Awakening", "Efflorescence"], ["Buster Sword", "Hydra's Growth"])
# 27/11 23:00 (Juan consiguió Harmonize): la metió por Goobbue Gardener (+0,6 en B2; por Heroic era +1,1).
DECKS["Blor física 27/11b"] = swap_many(DECKS["Blor física 27/11"], ["Goobbue Gardener"], ["Harmonize"])
# 28/11 (Juan consiguió Kodama's Reach): entra por Gemhide Sliver (+0,9 en B2).
DECKS["Blor física 28/11"] = swap_many(DECKS["Blor física 27/11b"], ["Gemhide Sliver"], ["Kodama's Reach"])
# 28/11 noche (Juan): Strong Back por Satyr Grovedancer, Fireshrieker por Thrashing Brontodon, Beast Within por Wild Onslaught.
DECKS["Blor física 28/11b"] = swap_many(DECKS["Blor física 28/11"],
    ["Satyr Grovedancer", "Thrashing Brontodon", "Wild Onslaught"], ["Strong Back", "Fireshrieker", "Beast Within"])
# 29/11 (Juan): Inspiring Statuary por Elvish Rejuvenator (no le gusta mandar 4 cartas al fondo); −0,3 en B2.
DECKS["Blor física 29/11"] = swap_many(DECKS["Blor física 28/11b"], ["Elvish Rejuvenator"], ["Inspiring Statuary"])
# 29/11 noche (Juan): Super State por Toski, Hunter's Blowgun por Oasis Gardener, Reach for the Sky por Coalition Relic,
# Primal Might por Pollenbright Druid y un Forest por Command Tower.
DECKS["Blor física 29/11b"] = swap_many(DECKS["Blor física 29/11"],
    ["Toski, Bearer of Secrets", "Oasis Gardener", "Coalition Relic", "Pollenbright Druid", "Command Tower"],
    ["Super State", "Hunter's Blowgun", "Reach for the Sky", "Primal Might", "Forest"])
# 02/12 (Juan): The Black Arrow por Inspiring Statuary (alcance contra voladores; empate en el simulador).
DECKS["Blor física 02/12"] = swap_many(DECKS["Blor física 29/11b"], ["Inspiring Statuary"], ["The Black Arrow"])
# 02/12 tarde: candidata para Inti B2 (sin aprobar): 4 fogs (medida en la mesa Inti B2).
DECKS["Blor Inti fogs"] = swap_many(DECKS["Blor física 02/12"],
                                    ["Silken Strength", "Thought Vessel", "Primal Might", "Mammoth Growth"],
                                    ["Root Snare", "Obscuring Haze", "Moment's Peace", "Constant Mists"])
# 02/12 tarde (Juan aprobó los 5): lo que se puede hacer ya y la lista completa para Inti.
DECKS["Blor física 02/12b"] = swap_many(DECKS["Blor física 02/12"], ["Silken Strength", "Stony Strength"],
                                        ["Root Snare", "Loxodon Warhammer"])
DECKS["Blor Inti"] = swap_many(DECKS["Blor física 02/12b"], ["Thought Vessel", "Primal Might", "Mammoth Growth"],
                               ["Obscuring Haze", "Moment's Peace", "Constant Mists"])
# Plan v3 (02/12 tarde, Juan: "reordena los pasos y cartas que entren según creas conveniente").
# Parte de la física 02/12b. Paso 1 = los fogs de Inti (Fog en vez de Constant Mists: mide igual y cuesta USD 0,39
# contra 22,99). Fuera de la 1.9: Forgotten Ancient, Primal Bellow, Hunter's Insight, Rishkar's Expertise (sus cupos
# los toman Root Snare, Moment's Peace, Fog y Loxodon Warhammer), Nature's Claim (se queda Conqueror's Flail, Juan)
# y Commander's Plate (se queda Zopandrel: +0,2 y USD 45 menos). El paso 9 = Blor 1.10.
PLAN = [
    ("1", [("Obscuring Haze", "Thought Vessel"), ("Moment's Peace", "Primal Might"), ("Fog", "Mammoth Growth")]),
    ("2", [("Keen Sense", "Heroic Intervention"), ("Avarice Amulet", "Traverse the Outlands"),
           ("Thickest in the Thicket", "Reach for the Sky"), ("Court of Garenbrig", "Mind Stone"), ("War Room", "Study Hall")]),
    ("3", [("Level Up", "World War Hulk"), ("Lion Umbra", "Bestow Greatness"), ("Short Bow", "Drover of the Mighty"),
           ("Bugenhagen, Wise Elder", "Adventurous Impulse")]),
    ("4", [("Bone Sabres", "Selvala, Heart of the Wilds"), ("Staff of Titania", "Colossus Hammer"),
           ("Crystalline Armor", "Flourishing Strike"), ("Indomitable Might", "The Black Arrow"),
           ("Ancestral Mask", "Gavel of the Righteous")]),
    ("5", [("Rampant Growth", "Twitching Doll"), ("Nature's Lore", "Hunter's Blowgun"), ("Utopia Sprawl", "Moss Diamond"),
           ("Fyndhorn Elves", "Fertilid"), ("Basilisk Collar", "Prey Upon"), ("Belt of Giant Strength", "Rabid Bite")]),
    ("6", [("Skyshroud Claim", "Skullclamp"), ("Castle Garenbrig", "Path of Ancestry")]),
    ("7", [("Power Fist", "Implement of Ferocity"), ("Necklace of Girion", "Long-Lost Lances"),
           ("Birds of Paradise", "The Earth Crystal"), ("Berserk", "Gaea's Embrace"), ("Bear Umbra", "Shadowspear")]),
    ("8", [("Talon Gates of Madara", "Access Tunnel"), ("Dryad Arbor", "Forest"), ("Reliquary Tower", "Forest"),
           ("Witch's Clinic", "Roiling Canopy"), ("Rogue's Passage", "Forest")]),
    ("9", [("Nykthos, Shrine to Nyx", "Forest"), ("Boseiju, Who Endures", "Forest")]),
]
_prev = "Blor física 02/12b"
for _k, _sw in PLAN:
    DECKS[f"Blor física paso {_k}"] = swap_many(DECKS[_prev], [o for _, o in _sw], [i for i, _ in _sw])
    _prev = f"Blor física paso {_k}"

# 02/12 tarde: base para la lista objetivo nueva (1.9 + los 4 cupos fijos de Inti; Haze ya estaba).
DECKS["Blor 1.10 base"] = swap_many(DECKS["Blor 1.9"],
                                    ["Forgotten Ancient", "Primal Bellow", "Hunter's Insight", "Rishkar's Expertise"],
                                    ["Root Snare", "Moment's Peace", "Constant Mists", "Loxodon Warhammer"])
# Lista objetivo nueva (02/12 tarde): 1.10 base con Fog por Constant Mists, Conqueror's Flail por Nature's Claim y
# Zopandrel por Commander's Plate. Hexhaven Invigorator por Fanatic of Rhonas (Juan 02/12: Fanatic está en Gorma
# y no quiere proxy; Hexhaven le gusta). = paso 9.
DECKS["Blor 1.10"] = swap_many(DECKS["Blor 1.10 base"],
                               ["Constant Mists", "Nature's Claim", "Commander's Plate", "Fanatic of Rhonas"],
                               ["Fog", "Conqueror's Flail", "Zopandrel, Hunger Dominus", "Hexhaven Invigorator"])
from collections import Counter as _C
assert _C(DECKS["Blor física paso 9"]) == _C(DECKS["Blor 1.10"]), (_C(DECKS["Blor física paso 9"]) - _C(DECKS["Blor 1.10"]), _C(DECKS["Blor 1.10"]) - _C(DECKS["Blor física paso 9"]))
