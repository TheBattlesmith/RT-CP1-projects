# Roman Torres, period 1, Final Project

import random

# Esuring that items don't respawn by putting them outside the loop
blade = True
gremlin1 = True

# overall stupid proofing lists
locations = ["dining room","lavatory", "gallery", "bedroom", "office", "main hall","glyph room", "kitchen", "library"]


# Percent function
def chance():
    percent = random.randint(1,100)
    return percent




# CHARACTER CREATION



def skills():
    skill_num = 0
    available = ["toughness", "accuracy", "sanity", "observation", "stealth", "memory"]
    chosen = []
    while True:
        skill_num += 1
        while True:
            try:
                skill = input("What skills would you like to have (you get four, but can choose the same skill more than once)? \n\nToughness, Accuracy, Sanity, Observation, Stealth, Memory. ").lower().strip()
                if skill not in available:
                    raise TypeError("That wasn't an option")
            except:
                print("That wasn't an option")
            else:
                break
        chosen.append(skill)
        if skill_num == 4:
            break
    return chosen

def inventory_add(add):
    if add == "sword":
        inventory["sword"] = "weapon"
    if add == "pistol":
        inventory["pistol"] = "weapon"

def bonuses_stats():
    hp = 50
    ac = 60
    sanity = 30
    accuracy = 0
    observation = 0
    stealth = 0
    memory = 0
    skill = skills()
    if "toughness" in skill:
        for i in skill:
            if i == "toughness":
                hp += 10
    if "accuracy" in skill:
        for i in skill:
            if i == "accuracy":
                accuracy += 10
    if "sanity" in skill:
        for i in skill:
            if i == "sanity":
                sanity += 7
    if "observation" in skill:
        for i in skill:
            if i == "observation":
                observation +=10
                ac += 6
    if "stealth" in skill:
        for i in skill:
            if i == "stealth":
                stealth += 10
    if "memory" in skill:
        for i in skill:
            if i == "memory":
                memory += 10
    bonus = [hp,sanity,accuracy,observation,stealth,memory,ac]
    return bonus



# COMBAT FUNCTIONS

def weapons(inventory):
    available_w = ["run", "fists" ]
    for i in inventory:
        if inventory[i] == "weapon":
            available_w.append(i)
    return available_w


def gremlin_fight(gremlin,inventory,current_hp,ac,bonus):
    gremlin_hp = 100
    gremlin_ac = 50
    room = "m"
    m = chance() + bonus[4]
    p_weapons = weapons(inventory)

    while room!= "main hall": 
        if m <= 50 :
            # GREMLIN'S TURN

            g_attack = chance()
            if g_attack >= ac:
                current_hp -= (g_attack - ac)
                print("\nThe gremlin strikes you\n")
                print(f"You are now at -{current_hp}- hit points.")
            else:
                print("The gremlin attacks, but misses.")
            if current_hp <= 0:
                print("\n...The room goes dark as the gremlin's claws rake over your throat... and you die...\n")
                death = True
                return death

            # PLAYER'S TURN
            print("\nYour available actions are --- ", end="")
            print(*p_weapons)
            while True:
                try:
                    fight = input("\nWhat would you like to do/use? ").strip().lower()
                    if fight not in p_weapons:
                        raise TypeError("That wasn't an option.")
                except:
                    print("That wasn't an option.")
                else:
                    break

            if fight != "run":
                attack = chance() + bonus[2]
                if attack >= gremlin_ac:
                    if fight == "fists":
                        gremlin_hp -= (attack - gremlin_ac)
                    if fight == "sword":
                        gremlin_hp -= (attack + 8 - gremlin_ac)
                    if fight == "pistol":
                        gremlin_hp -= (attack + 15 - gremlin_ac)
                    print(f"You hit the gremlin is now at -{gremlin_hp}- hit points.")
                else:
                    print("You missed!")
            else:
                print("You run out of the room and notice the gremlin seems unable to follow.")
                room = "main hall"

            if gremlin_hp <= 0:
                gremlin = False
                treasure = random.randint(1,5)
                if treasure == 1 or treasure == 2:
                    inventory["accuracy jewel"] = "A magic stone that increases the combat efficiency of those who possess it."
                    bonus[2] += 5
                if treasure == 3 or treasure == 4:
                    inventory["tough stone"] = "A magic stone that increases the combat efficiency of those who posses it."
                    bonus[0] += 5
                if treasure == 5:
                    inventory["recollection rock"] = "A magic rock that increases the chance of remembering key information."
                    bonus[5] += 5
                return gremlin 


            
        if m >= 50 :


            # PLAYER'S TURN
            print("\nYour available actions are --- ", end="")
            print(*p_weapons)
            while True:
                try:
                    fight = input("\nWhat would you like to do/use? ").strip().lower()
                    if fight not in p_weapons:
                        raise TypeError("That wasn't an option.")
                except:
                    print("That wasn't an option.")
                else:
                    break

            if fight != "run":
                attack = chance() + bonus[2]
                if attack >= gremlin_ac:
                    if fight == "fists":
                        gremlin_hp -= (attack - gremlin_hp)
                    if fight == "sword":
                        gremlin_hp -= (attack + 8 - gremlin_hp)
                    if fight == "pistol":
                        gremlin_hp -= (attack + 15 - gremlin_hp)
                    print(f"You hit the gremlin is now at -{gremlin_hp}- hit points.")
                else:
                    print("You missed!")
            else:
                print("You run out of the room and notice the gremlin seems unable to follow.")
                room = "main hall"

            if gremlin_hp <= 0:
                gremlin = False
                treasure = random.randint(1,5)
                if treasure == 1 or treasure == 2:
                    inventory["accuracy jewel"] = "A magic stone that increases the combat efficiency of those who possess it."
                    bonus[2] += 5
                if treasure == 3 or treasure == 4:
                    inventory["tough stone"] = "A magic stone that increases the combat efficiency of those who posses it."
                    bonus[0] += 5
                if treasure == 5:
                    inventory["recollection rock"] = "A magic rock that increases the chance of remembering key information."
                    bonus[5] += 5
                return gremlin 

            # GREMLIN'S TURN

            g_attack = chance()
            if g_attack >= ac:
                current_hp -= (g_attack - ac)
                print("\nThe gremlin strikes you\n")
                print(f"You are now at -{current_hp}- hit points.")
            else:
                print("The gremlin attacks, but misses.")
            if current_hp <= 0:
                print("\n...The room goes dark as the gremlin's claws rake over your throat... and you die...\n")
                death = True
                return death




            
def ghost_fight(ghost,inventory,current_sanity,ac,sanity_max):
    ghost_hp = 160
    ghost_ac = 40
    room = "m"
    m = chance() + bonus[4]
    p_weapons = weapons()

    while room != "main hall": 
        if m <= 50 :
            # GHOST TURN

            g_attack = chance()
            if g_attack >= ac:
                current_hp -= (g_attack - ac)
                print("\nThe ghost screams")
                print(f"You are now at -{current_hp}- hit points.")
            else:
                print("The ghost tries to scream but it's out of breath.")
            if current_hp <= 0:
                print("\n...The room goes dark as the ghost's scream fills your ears... and you die...\n")
                death = True
                return death

            # PLAYER'S TURN
            print("\nYour available actions are --- ", end="")
            print(*p_weapons)
            while True:
                try:
                    fight = input("\nWhat would you like to do/use? ").strip().lower()
                    if fight not in p_weapons:
                        raise TypeError("That wasn't an option.")
                except:
                    print("That wasn't an option.")
                else:
                    break

            if fight != "run":
                attack = chance() + bonus[2]
                if attack >= ghost_ac:
                    if fight == "fists":
                        ghost_hp -= attack - ghost_hp
                    if fight == "sword":
                        ghost_hp -= attack + 8 - ghost_hp
                    if fight == "pistol":
                        ghost_hp -= attack + 15 - ghost_hp
            else:
                print("You run out of the room and notice the gremlin seems unable to follow.")
                room = "main hall"

            if ghost_hp <= 0:
                ghost = False
                treasure = random.randint(1,5)
                if treasure == 1 or treasure == 2:
                    inventory["monacle of sight"] = "A strange lens that lets you see more while you have it."
                    bonus[3] += 10
                if treasure == 3 or treasure == 4:
                    inventory["Ghost shoe"] = "Your feet become far quieter when you wear these."
                    bonus[4] += 10
                if treasure == 5:
                    inventory["A gentle voice"] = "A small music box that soothes your mind."
                    bonus[1] += 10
    


# ROOM FUNCTIONS



def dining_room(room, blade):

    # stupid list
    
    interactable = ["sword", "table", "maniquin", "maniquins", "armor", "chairs", "leave", "inventory"]


    # Interact dictionary
    sword ={
        "take": "\nYou pull, but it doesn't move.",
        "speak": "\nwhat would you like to say? ",
        "inspect": "\nIt is thoroughly unremarkable",
        "Leave": "\nYou leave the sword"
    }


    # Room description
    print("\n\nThe room is dark and twelve mannequins wearing medieval armor sit about a large, round, central table. A thirteenth mannequin in a crown lies in the center of the table in a pool of blood, a sword stuck in its back.\n\n")


    # Interact script
    while room != "main hall":

        # HINTS
        find = chance()
        find+=bonus[3]
        if find >= 30:
            print("\nAs you look over this scene, you notice that the blood writes... 'say the sword’s name.'\n")
        hint = chance()
        hint+=bonus[5]
        if hint >= 70:
            print("\nYou remember that king Arthur had two swords.\n")
        if hint >= 100:
            print("\nFrom the deep recesses of your mind you remember all but the first letter of Arthur’s second blade… _larent.\n")


        
        while True:
            try:
                interact = input("\nWhat would you like to interact with, or would you like to leave? ").lower().strip()
                if interact not in interactable:
                    raise TypeError("You can't do that.")
            except:
                print("you can't do that.")
            else:
                break

        if interact =="sword" and blade:
            while True:
                try:
                    working = input("\n\nwhat would you like to do? \n(take, speak, inspect, or leave) ").lower().strip()
                    if working not in sword:
                        raise TypeError("That wasn't an option.")
                except:
                    print("That wasn't an option.")
                else:
                    break
                
            if working != "speak":
                print(sword[working])
            if working == "speak":
                which = input("\nwhat would you like to say? ").lower().strip()

                if which == "clarent":
                    print("\nThe sword flies from the maniquin, shifting its form to become a beautiful rapier that fits your grip perfectly. it then shrinks and flies into your inventory.\n")
                    blade = False
                    inventory_add("sword")
                else:
                    print("\nNothing happens.")
        elif interact == "leave":
            print("\nYou exit the room.")
            room = "main hall"
        elif interact == "inventory":
            print(inventory)
        else:
            print("\nYour hand passes through it.\n")



def lavatory(room, gremlin,inventory,current_hp,ac,bonus):
    # stupid list
    interactable = ["wash","leave","inventory"]



    # Room description
    while room == "lavatory":
        if gremlin:
            print("\n\nThe room is uncomfortably damp, roaches' feet click continuously over the walls. From the back corner, atop the cracked vanity, you spot a short, yellow-eyed creature with green skin and pointy ears. A roach in its mouth crunches as its moldy, yellow teeth crush it... You can tell it's a truly evil beast.\n\n")

            
            return gremlin_fight(gremlin,inventory,current_hp, ac,bonus )
    
        else:
            print("\n\nThe room is uncomfortably damp, roaches' feet click continuously over the walls. Other than that though, nothing much to report.\n\n")
        while True:
            try:
                working = input("\nWould you like to (wash up or leave) ").lower().strip()
                if working not in interactable:
                    raise TypeError("You can't do that.")
            except:
                print("you can't do that.")
            else:
                break
        if working == "wash up":
            if current_hp < hp_max:
                current_hp += random.randint(1,10)
                print(f"\n{current_hp} is your current hit points.\n")
            else:
                print("\nYou can't heal.\n")
        elif working == "inventory":
            print(inventory)
        else:
            print("\nYou exit the room.\n")
            room = "main hall"
        return False








# GAME PLAY




# Stats
death = False
bonus = bonuses_stats()
ac = bonus[6]
hp_max = bonus[0]
current_hp = hp_max
sanity_max = bonus[1]
current_sanity = sanity_max

# Starting Inventory
inventory ={
    "ID": "Much of your information is scratched out but you can still make out a name… Alex Semloh",
    "Old letter": "It says - Be at the Weston manor tomorrow."
}
beans = True
while beans == True:
    while True:
        try:
            room = input("Where would you like to go? ")
            if room not in locations:
                raise TypeError("That wasn't an option.")
        except:
            print("That wasn't an option.")
        else:
            break

    if room == "dining room":
        dining_room(room, blade)
    if room == "lavatory":
        gremlin1 = lavatory(room,gremlin1,inventory,current_hp,ac,bonus)