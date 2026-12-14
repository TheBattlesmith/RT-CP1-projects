# Roman Torres, period 1, Final Project

import random, time


# overall stupid proofing lists
locations = ["dining room","lavatory", "gallery", "bedroom", "office", "main hall","glyph room", "kitchen", "library", "no", "inventory"]
yn = ["yes","no","y","n"]

# Percent function
def chance():
    percent = random.randint(1,100)
    return percent




# CHARACTER CREATION



def skills():
    skill_num = 0
    available = ["toughness", "accuracy", "sanity", "observation", "stealth", "memory"]
    chosen = []
    print("What skills would you like to have (you get four, but can choose the same skill more than once.)")
    round =1
    while True:
        
        skill_num += 1
        while True:
            
            try:
                skill = input(f"Skill #{round} \n\nToughness, Accuracy, Sanity, Observation, Stealth, Memory. ").lower().strip()
                if skill not in available:
                    raise TypeError("That wasn't an option")
            except:
                print("That wasn't an option")
            else:
                break
        chosen.append(skill)
        round+=1

        if skill_num == 4:
            break
    return chosen

def inventory_add(add):
    if add == "sword":
        inventory["sword"] = "weapon"
    if add == "pistol":
        inventory["pistol"] = "weapon"

def bonuses_stats():
    hp = 60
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
                sanity += 5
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
    time.sleep(3)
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
                print("\n...The room goes dark as the gremlin's claws rake over your throat a horrid cackle rings in your ear before a voice says, 'shall we play once more'... and you die...\n")
                death = "dead"
                return True, current_hp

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
                    print(f"You hit! the gremlin is now at -{gremlin_hp}- hit points.")
                else:
                    print("You missed!")
            else:
                print("You run out of the room and notice the gremlin seems unable to follow.")
                room = "main hall"
                return True, current_hp

            if gremlin_hp <= 0:
                print("\nThe evil creature crumples to the ground, dead! Your body tingles as you are forcefully ejected from the room... You might want to go back in though.")
                print("A stone appears in your pocket.")
                if "gremlin stone #1" not in inventory:
                    inventory["gremlin stone #1"] = "An odd trinket... it seems completely ordinary."
                elif "gremlin stone #2" not in inventory:
                    inventory["gremlin stone #2"] = "An odd trinket... it seems completely ordinary."
                elif "gremlin stone #3" not in inventory:
                    inventory["gremlin stone #3"] = "An odd trinket... it seems completely ordinary."
                return False, current_hp


            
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
                return True, current_hp
            
            if gremlin_hp <= 0:
                print("\nThe evil creature crumples to the ground, dead! Your body tingles as you are forcefully ejected from the room... You might want to go back in though")
                print("A stone appears in your pocket.")
                if "gremlin stone #1" not in inventory:
                    inventory["gremlin stone #1"] = "An odd trinket... it seems completely ordinary."
                elif "gremlin stone #2" not in inventory:
                    inventory["gremlin stone #2"] = "An odd trinket... it seems completely ordinary."
                elif "gremlin stone #3" not in inventory:
                    inventory["gremlin stone #3"] = "An odd trinket... it seems completely ordinary."
                return False, current_hp

            # GREMLIN'S TURN

            g_attack = chance()
            if g_attack >= ac:
                current_hp -= (g_attack - ac)
                print("\nThe gremlin strikes you\n")
                print(f"You are now at -{current_hp}- hit points.")
            else:
                print("The gremlin attacks, but misses.")
            if current_hp <= 0:
                print("\n...The room goes dark as the gremlin's claws rake over your throat a horrid cackle rings in your ear before a voice says, 'shall we play once more'... and you die...\n")
                death = "dead"
                return True, current_hp

    
def boss_fight(gremlin,inventory,current_hp,ac,bonus, current_sanity):
    gremlin_hp = 350
    gremlin_ac = 60
    room = "m"
    m = chance() + bonus[4]
    p_weapons = weapons(inventory)
    time.sleep(3)
    while room!= "main hall": 
        if m <= 50 :
            # GREMLIN'S TURN

            g_attack = chance()
            if g_attack >= ac:
                current_hp -= (g_attack + 10 - ac)
                print("\nThe gremlin lord strikes you\n")
                print(f"You are now at -{current_hp}- hit points.")
                current_sanity -= random.randint(1,3)
                print(f"\nYour sanity begins to crack, current sanity -{current_sanity}- ")
            else:
                print("The gremlin lord attacks, but misses.")
            if current_hp <= 0:
                print("\n...The room goes dark as the gremlin lord's claws rake over your throat a horrid cackle rings in your ear before a voice says, 'shall we play once more'... and you die...\n")
                death = "dead"
                return True, current_hp, current_sanity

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
                        gremlin_hp -= (attack + 15 - gremlin_ac)
                    if fight == "pistol":
                        gremlin_hp -= (attack + 25 - gremlin_ac)
                    print(f"You hit! the gremlin lord is now at -{gremlin_hp}- hit points.")
                else:
                    print("You missed!")
            else:
                print("You run out of the room and notice the gremlin lord seems unable to follow.")
                room = "main hall"
                return True, current_hp, current_sanity

            if gremlin_hp <= 0:
                print("\nThe evil creature crumples to the ground, dead! Your body tingles as you are forcefully ejected from the room... You might want to go back in though.")
                print("The Gremlin Lord's tailsman appears in your pocket.")
                inventory["Gremlin lord's talisman"] = "An odd trinket... it pulses with hidden power."
                return False, current_hp,current_sanity


            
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
                        gremlin_hp -= (attack - gremlin_ac)
                    if fight == "sword":
                        gremlin_hp -= (attack + 15 - gremlin_ac)
                    if fight == "pistol":
                        gremlin_hp -= (attack + 25 - gremlin_ac)
                    print(f"You hit the gremlin lord is now at -{gremlin_hp}- hit points.")
                else:
                    print("You missed!")
            else:
                print("You run out of the room and notice the gremlin lord seems unable to follow.")
                room = "main hall"
                return True, current_hp,current_sanity
            
            if gremlin_hp <= 0:
                print("\nThe evil creature crumples to the ground, dead! Your body tingles as you are forcefully ejected from the room... You might want to go back in though")
                print("The Gremlin Lord's tailsman appears in your pocket.")
                inventory["Gremlin lord's talisman"] = "An odd trinket... it pulses with hidden power."
                return False, current_hp,current_sanity

            # GREMLIN'S TURN

            g_attack = chance()
            if g_attack >= ac:
                current_hp -= (g_attack + 10 - ac)
                print("\nThe gremlin lord strikes you\n")
                print(f"You are now at -{current_hp}- hit points.")
                current_sanity -= random.randint(1,3)
                print(f"\nYour sanity begins to crack, current sanity -{current_sanity}- ")
            else:
                print("The gremlin lord attacks, but misses.")
            if current_hp <= 0:
                print("\n...The room goes dark as the gremlin lord's claws rake over your throat a horrid cackle rings in your ear before a voice says, 'shall we play once more'... and you die...\n")
                death = "dead"
                return True, current_hp,current_sanity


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
    time.sleep(3) # time.sleep() makes the program pause a set amount of seconds, so 1 is one second, 60 is one minute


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
        if hint >= 95:
            print("\nFrom the deep recesses of your mind you remember all but the first letter of Arthur’s second blade… _larent.\n")

        time.sleep(3)
        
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
            time.sleep(3)
            
            return gremlin_fight(gremlin,inventory,current_hp, ac,bonus )
    
        else:
            print("\n\nThe room is uncomfortably damp, roaches' feet click continuously over the walls. Other than that though, nothing much to report.\n\n")
        while True:
            try:
                working = input("\nWould you like to (wash or leave) ").lower().strip()
                if working not in interactable:
                    raise TypeError("You can't do that.")
            except:
                print("you can't do that.")
            else:
                break
        if working == "wash up" or working == "wash":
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
            return False, current_hp

def gallery(inventory):
    actions = ["leave", "check inventory", "inventory"]
    while True:
        print("\nyou enter the room, a musty stench wafts through the air. Paintings line the walls, each one with claw marks down the middle… except one… yes, a single piece hangs on the far wall, the Mona Lisa. Aside from that though, nothing to report.\n")
        time.sleep(3)
        while True:
            try:
                action = input("What would you like to do, leave or check inventory: ").lower().strip()
                if action not in actions:
                    raise TypeError("That wasn't an option.")
            except:
                print("That wasn't an option.")
            else:
                break
            
        if action == "leave":
            print("you exit the room.")
            return 
        else:
            for key, value in inventory.items():
                print(f"\n{key}: {value}")

def bedroom(room, gremlin,inventory,current_hp,ac,bonus,current_sanity,sanity_max):

    # stupid list
    interactable = ["sleep", "leave"]
    # Room description
    
    while room == "bedroom":
        if gremlin:
            print("\n\nThe room comfortable, warm, and decently lit. In fact, the only blemish to see is a large, yellow-eyed beast with green skin and pointy ears a bright stone hangs from its neck and a crown of horns sits atop its head... You can tell it's a truly evil beast.\n\n")
            time.sleep(3)
            
            return boss_fight(gremlin,inventory,current_hp, ac,bonus, current_sanity )
    
        else:
            print("\n\nThe room comfortable, warm, and decently lit. Other than that though, nothing much to report.\n\n")
        while True:
            try:
                working = input("\nWould you like to (sleep or leave) ").lower().strip()
                if working not in interactable:
                    raise TypeError("You can't do that.")
            except:
                print("you can't do that.")
            else:
                break
        if working == "sleep" or working == "bed":
            if current_sanity < sanity_max:
                current_sanity += random.randint(1,2)
                print(f"\n{current_sanity} is your current sanity.\n")
            else:
                print("\nYou can't heal.\n")
        elif working == "inventory":
            print(inventory)
        else:
            print("\nYou exit the room.\n")
            room = "main hall"
            return False, current_hp, current_sanity

def kitchen(room, gremlin,inventory,current_hp,ac,bonus, gun):


    # stupid list
    interactable = ["pistol", "gun", "leave", "inventory"]
    # Room description
    while room == "kitchen":
        if gremlin:
            print("\n\nThe overhead lights flicker as you enter the room, cracked tiles cover the red stained white walls. A short, yellow-eyed creature with green skin and pointy ears sits on the countertop, gnawing on what appears to be a human skull... You can tell it's a truly evil beast.\n\n")

            time.sleep(3)
            return gremlin_fight(gremlin,inventory,current_hp, ac,bonus )
    
        else:
            print("\n\nThe overhead lights flicker as you enter the room, cracked tiles cover the red stained white walls. A shining pistol rests upon the countertop.\n\n")
        while True:
            try:
                working = input("\nwhat would you like to interact with or would you like to leave. ").lower().strip()
                if working not in interactable:
                    raise TypeError("You can't do that.")
            except:
                print("you can't do that.")
            else:
                break
        if working == "pistol" and gun:
            print("\nThe pistol fits your grip perfectly. it then shrinks and flies into your inventory.\n")
            gun = False
            inventory_add("pistol")
            

        elif working == "inventory":
            print(inventory)
        elif working == "leave":
            print("\nYou exit the room.\n")
            room = "main hall"
            return False, current_hp
        else:
            print("Your hand passes through it.")
        

def office(bonus):
    print("You enter the room, it's simply a mess of papers")
    actions = ["search","read", "note", "leave", "yes"]
    while True:
        search = chance() + bonus[3]
        if search >= 100:
            
            print("You see that worn and shredded papers are scattered everywhere, in fact, the only place that isn’t a mess is a single spot on the desk with a note.")
            time.sleep(3)
            while True:
                try: 
                    act = input("Would you like to read the paper, or leave? ").lower().strip()
                    if act not in actions:
                        raise TypeError("Your can't do that.")
                except:
                    print("you can't do that.")
                else:
                    break

            if act == "leave":
                print("You exit the room.")
                return
            else:
                print("\nThe note says in crooked letters — It’s beautiful, as he continues to obey my voice, I shall thrive. I haven’t felt this powerful in years. So long as he holds treasures... the treasures that tie, even denial shan't save h... - it scrawls out into mere scribbles. \n")
        else:
            print("You see that worn and shredded papers are scattered everywhere. Otherwise, nothing to report.")
            while True:
                try: 
                    act = input("Would you like to search or leave? ").lower().strip()
                    if act not in actions:
                        raise TypeError("Your can't do that.")
                except:
                    print("you can't do that.")
                else:
                    break
                
            if act == "yes" or act == "leave":
                print("You exit the room.")
                return
            

def library():
    print("You enter a cozy room full of dusty books")
    while True:
        interactable = ['medieval myths', 'birds', 'cooking', 'how to make a spoon', "leave"]
        books = {
            "medieval myths": "\n\nYou open the book and see that all the pages are blank except one --- The legend of King Arthur, this legend tells of a boy who weilded not only the blade excalibur, but also the mighty sword Clarent. He also was said to frequently visit an old man, named Merlin, who... etc\n\n",
            
            "birds": "\n\nIt's blank aside from one page --- Chickens, Pheasants, Roosters, Turkey, Eagles, Hawks... etc\n\n",

            "cooking": "\n\nIt's blank aside from one page --- If you want to make steak, first you'll have to find a cow (preferably one that's old and can't run away)... etc\n\n",

            "how to make a spoon": "\n\nIt's blank aside from one page --- First, you'll have to get metal, then you forge it into a spoon.\n\n"
        }

        print("\nFour in particular catch your eye --- 'Medieval Myths', 'Birds', 'Cooking', and 'How to Make a Spoon'")
        time.sleep(3)
        while True:
            try:
                interact = input("\nWhat would you like to interact with, or would you like to leave? ").lower().strip()
                if interact not in interactable:
                    raise TypeError("You can't do that.")
            except:
                print("you can't do that.")
            else:
                break

        if interact != "leave":
            print(books[interact])
        if interact == "leave":
            return

# GAME PLAY

gremlin_might = 0
game = True

while game:
    # Stats
    # Esuring that items respawn by putting them outside the main loop and in the total loop
    anger = 0
    blade = True
    gun = True
    gremlin1 = True
    gremlin2 = True
    gremlin3 = True
    death = False
    bonus = bonuses_stats()
    ac = bonus[6]
    hp_max = bonus[0] + (gremlin_might*5)
    current_hp = hp_max
    sanity_max = bonus[1]
    current_sanity = sanity_max

    # Starting Inventory
    inventory ={
        "ID": "Much of your information is scratched out but you can still make out a name… Alex Semloh",
        "Old letter": "It says - Be at the Weston manor tomorrow."
    }

    print("You wake up, eyes fluttering open to see only a long hallway with velvet carpeting... you can't seem to remember even your own name... several doors line the hall, but one in particular catches your attention. \n\n A strange final door covered in glyphs hums quietly at the end of the hall.")
    time.sleep(3)
    beans = True
    while beans == True:
        if current_sanity <= 0:
            print("\nYou see the room begin to spin as you're reduced to nothing but a babbling idiot... as you slip into insanity, you hear elderly woman's voice.\n\n-What a shame I had such high hopes for you this time, no matter, just keep going.\n")
            beans = False
        else:
            print("\nYou can go into a room: kitchen, library, lavatory, dining room, gallery, glyph room, office, bedroom, main hall, or inventory\n")
            print(f"Your current sanity is, {current_sanity}\n")
            while True:
                try:
                    time.sleep(1)
                    room = input("A voice in the back of your head says, 'Go into a room...' ").lower().strip()
                    if room not in locations:
                        raise TypeError("That wasn't an option.")
                except:
                    print("That wasn't an option.")
                else:
                    break

            # USER ACTIONS

            if room == "inventory":
                print(f"Your hit points---{current_hp}")
                for key, value in inventory.items():
                        print("\n\n")
                        print(f"\n{key}: {value}")
                        print("\n\n")
                while True:
                    try:
                        drop = input("Would you like to drop something (Y/N). ")
                        if drop not in yn:
                            raise TypeError("That wasn't an option.")

                    except:
                        print("You can't do that.")
                    else:
                        break
                    if drop == "yes" or drop == "y":
                        print("You find that no matter what, any dropped items simply teleport back to your pocket.")
                    else:
                        print("okay")

            if room == "main hall":
                print("\nYou are already here but I suppose I can describe it again... You see only a long hallway with velvet carpeting, several doors line the hall, but one in particular catches your attention. A strange final door covered in glyphs hums quietly at the end of the hall.\n")
            if room == "dining room":
                dining_room(room, blade)
            if room == "lavatory":
                lav = lavatory(room,gremlin1,inventory,current_hp,ac,bonus)
                gremlin1 = lav[0]
                current_hp = lav[1]
                if current_hp <= 0:
                    beans = False
            if room == "gallery":
                gallery(inventory)
            if room == "bedroom":
                bed = bedroom(room, gremlin2,inventory,current_hp,ac,bonus,current_sanity, sanity_max)
                if len(bed) == 2:
                    gremlin2 = bed[0]
                    current_hp = bed[1]
                if len(bed) == 3:
                    gremlin2 = bed[0]
                    current_hp = bed[1]
                    current_sanity = bed[2]
                if "Gremlin lord's talisman" in inventory:
                    hp_max += 40
                    gremlin_might += 1
                if current_hp <= 0:
                    beans = False
            if room == "kitchen":
                kit = kitchen(room, gremlin3,inventory,current_hp,ac,bonus, gun)
                gremlin3 = kit[0]
                current_hp = kit[1]
                if current_hp <= 0:
                    beans = False
                if "pistol" in inventory:
                    gun = False
            if room == "office":
                office(bonus)
            if room == "library":
                library()

            

            if room == "glyph room":
                if len(inventory) == 7:
                    while True:
                        try:
                            paint = input("A message appears on the door. 'Say the first word of paint': ").lower().strip()
                        except:
                            print("That wasn't the answer.")
                        else:
                            break
                    if paint == "mona":
                        print("\n\nYou walk into an old room, one far older than the house you are in, farther away from you, an ancient woman hunches over a black pot hanging over green flames. She looks up at you with wild eyes, and says -\n\nFinally, you’re here. It took you a little longer this time. No matter\n\n")
                        print("without warning, the witch extends her gnarled finger and you feel yourself losing consciousness. Before you black out, you hear her mutter, I feel like something’s wrong… \n\nThen there's nothing, but darkness.")
                        beans = False
                    else:
                        print("That wasn't the answer.")
                else:
                    print("It looks like there are slots in the door for certain items, you should collect more things from the house... maybe some items are hidden in the rooms, you heard scratching from one of them though, maybe there's a guard...")
            if room == "no" and len(inventory) == 2:
                anger+=1
                if anger == 1:
                    print("\nWhat do you mean? I said go into a room.\n")
                if anger == 2:
                    print("\nI don't think you understand. You have to go into a room!\n")
                if anger == 3:
                    print("No! Please!")
                if anger == 4:
                    print("\nThe hall disolves around you, opening to a night sky and chilled air. You see a haggard woman sitting where the glyph room would have been. She's screaming as her body dissolves into dust. Congradulations... You've done it... You've escaped Weston manor.")
                    game = False
                    beans = False
            if room == "no" and len(inventory) >= 3:
                print("The objects in your pockets pulse and nothing happens.")
        current_sanity-=1