#farm simulator
import time, sys, math, random, os, io
from collections import Counter
#https://www.alt-codes.net/square-symbols

is_running = True
tools = []
seeds = []
crops = []
crops_seed = []
animals = []
murked_animals = [] 
plots = ["□", "□"]
fence = ["⛶", "⛶"]
balance = 0
times = 1
plow_durability = 10
breeding_gem = False
breeding_gem_durability = 0
plow_multiplier = 1
positive_answers = ["yes", "sure", "ofc", "mhm", "yeah", "y", "ye", "q", "ok", "k", "yar"]
negative_answers = ["no", "nope", "nah", "nop", "n", "never", "na"]
valid_answers = set(positive_answers + negative_answers)
placed_animals = []
# □□□□
#▩▩▩▩▩
#⛶⛶⛶⛶⛶
#▣▣▣▣▣
    
    #welcome screen
while is_running:
    
    def show_plot():
        print("Your current plot is: ")
        for plot in plots: 
            print(plot, end=" ")
        print(" ")

    def show_seed():
        print(r"""  
            ████                
        ██▒▒░░████            
        ██▓▓▒▒░░░░██          
        ██▓▓▓▓▒▒██          
            ██████    ██████  
                    ██░░░░▒▒██
                ██░░▒▒▒▒▓▓██
                ██▒▒▓▓████  
                    ████      
        """)

    def show_plow():
        print(r"""       
                     ███████
                    ██    █
                         █
                        █
                       █
                      █
                     █
                    █
    """)
        
    def show_train():
        frame1 = (r"""
                                        ~~
    :::::::::::::::::::::          o  _||
    :::::::::::::::::::::---------[|<[___]
    :::::::::::::::::::::| | | |  (_)    o
    """)
        
        frame2 = (r"""
                                  ~~
    :::::::::::::::          o  _|| ::::::
    :::::::::::::::---------[|<[___] :::::
    :::::::::::::::| | | |  (_)    o :::::
    """)
        
        frame3 = (r"""
                            ~~
    :::::::::          o  _|| ::::::::::::
    :::::::::---------[|<[___] :::::::::::
    :::::::::| | | |  (_)    o :::::::::::
    """)
        frame4 = (r"""
                    ~~
    :::       o  _|| :::::::::::::::::::::
    :::------[|<[___] ::::::::::::::::::::
    :::|| |  (_)    o ::::::::::::::::::::
                  
    """)
        frame5 = (r"""
                                                        ___
                                                ___..--'  .`.
                                        ___...--'     -  .` `.`.
                            ___...--' _      -  _   .` -   `.`.
                    ___...--'  -       _   -       .`  `. - _ `.`.
            __..--'_______________ -         _  .`  _   `.   - `.`.
            .`    _ /\    -        .`      _     .`__________`. _  -`.`.
        .` -   _ /  \_     -   .`  _         .`   |Train Depot|`.   - `.`.
        .`-    _  /   /\   -   .`        _   .`   |___________|  `. _   `.`.
    .`________ /__ /_ \____.`____________.`     ___       ___  - `._____`|
        |   -  __  -|    | - |  ____  |   | | _  |   |  _  |   |  _ |
        | _   |  |  | -  |   | |.--.| |___| |    |___|     |___|    |
        |     |--|  |    | _ | |'--'| |---| |   _|---|     |---|_   |
        |   - |__| _|  - |   | |.--.| |   | |    |   |_  _ |   |    |
     ---``--._      |    |   |=|'--'|=|___|=|====|___|=====|___|====|
     -- . ''  ``--._| _  |  -|_|.--.|_______|_______________________|
    `--._           '--- |_  |:|'--'|:::::::|:::::::::::::::::::::::|
    _____`--._ ''      . '---'``--._|:::::::|:::::::::::::::::::::::|
    ----------`--._          ''      ``--.._|:::::::::::::::::::::::|
    `--._ _________`--._'        --     .   ''-----..............LGB'
        `--._----------`--._.  _           -- . :''           -    ''
            `--._ _________`--._ :'              -- . :''      -- . ''
    -- . ''       `--._ ---------`--._   -- . :''
            :'        `--._ _________`--._:'  -- . ''      -- . ''
    -- . ''     -- . ''    `--._----------`--._      -- . ''     -- . ''
                                `--._ _________`--._
    -- . ''           :'              `--._ ---------`--._-- . ''    -- . ''
            -- . ''       -- . ''         `--._ _________`--._   -- . ''
    :'                 -- . ''          -- . ''  `--._----------`--._
    """)
        
        print(frame1)
        time.sleep(1)
        print(frame2)
        time.sleep(1)
        print(frame3)
        time.sleep(1)
        print(frame4)
        time.sleep(1)
        print(frame5)
        

    store = (r""" 
                   \  |  /         ___________
    ____________  \ \_# /         |  ___      |       _________
   |            |  \  #/          | |   |     |      | = = = = |
   | |   |   |  |   \\#           | |`v'|     |      |         |
   |            |    \#  //       |  --- ___  |      | |  || | |
   | |   |   |  |     #_//        |     |   | |      |         |
   |            |  \\ #_/_______  |     |   | |      | |  || | |
   | |   |   |  |   \\# /_____/ \ |      ---  |      |         |
   |            |    \# |+ ++|  | |  |^^^^^^| |      | |  || | |
   |            |    \# |+ ++|  | |  |^^^^^^| |      | |  || | |
^^^|    (^^^^^) |^^^^^#^| H  |_ |^|  | |||| | |^^^^^^|         |
   |    ( ||| ) |     # ^^^^^^    |  | |||| | |      | ||||||| |
   ^^^^^^^^^^^^^________/  /_____ |  | |||| | |      | ||||||| |
        `v'-                      ^^^^^^^^^^^^^      | ||||||| |
         || |`.      (__)    (__)                          ( )
                     (oo)    (oo)                       /---V
              /-------\/      \/ --------\             * |  |
             / |     ||        ||_______| \
            *  ||W---||        ||      ||  *
               ^^    ^^        ^^      ^^

    """)


    nicole = (r"""
                   .-'""''`-.
                   |        |
                  _(=(=(=)=))__.\
             .'`---.________.-'  |
             (    ||<o>| <o>`|   F
              `-._||   J_   )|.-'
                  `|`-'__`-'|/
                   |  `--'  |
                  .|        |
               .-' \    /  |`-._
            .-'     `.     /     \
           /\        \````'      |\
          /  L        \)-)|      / L
         |   |        |   |      | |
         /   |        | : |      / |
        |::  |        |.: |      | |
        |:  /|         \:.J      | |
        |    /         |   L     F |
        |    |         |   |    J   \
        |    |\\        \ : |    |:  |
        \\.--.| |       |   |    | .- L
        ).--.| |       | : |    |'.--|
        |   \\  |       |   |    F'    L
        |`  .| |_      |___|    F:    |
        |   :|  |`--._.|{-}|_.-'|     |
        J   :|  |       |       |     |
         L   /  F       |    |  JJ    J
         |   | J        |    |   L\    L
         |   | |        |        | \   |
         |   | |        \        J |   |
        /    \\ |        _        L 3) .-.
        |   (\\)J       J L       | ( / /`L
         \\\\\ |       | |       |  | <   \
          \\\\\|       | |   \   |   '`: \.`.
            `` |       F |       |      \:.\ \
               |      J  |       |       `:\`.`.
               |      |  |       |         \:.\ \
               |      |  J       |          `:\`.`.
               |      |   L      |            \:.\ \
               J      |   |      (             `:\`.`.
               |      |   /      |               \:.\ \
               |      |   \\     (                `:.`.\
               L `    )   )` `' '|                 `-._.`.
VK_____________\    ' /___| ' |  |____________________________
               |``  -'|   | | |  |
               | ""   |   J `    |
               |      |   |      |
               |      |   |      |
               J      |   |  .   |
               |      |   `.__.--'
               |      |      |    `.
               L      |     (       `.
                `-._.-'      `---.    `._
                |    |         \|_`.     )
                /    |              `---'
               /    F/
             .'    J|
            J     /
             `-.-'
------------------------------------------------
    """)
    butcher = (r"""
                  ,.---..
                ,'  `-'  `.
              ,/ `-.   ,-' \.
              )'`(6>\ /<6)''(
              `;    ) (    :'
               \   '.-.'   /
                )   ,_.   (
     _..---.__ /`. `'=`' ,<__..---._
   ,'    ._   '-._`-----','     _.  `.
  /  __    `      `---/`._/  ,'    -. ;-.-,
 / _    -.  `.\   `  /:o).`._   .- _ |.`.`|)
 |,---.._ ` .  '    /:::.. _/. ,  ___;    /
 \       `. ;      /:::..  > | ,-'   \   (
  /  )   /`/   \  /:::.. _/ _\| \   `/    \
 /  /   ' (`.    /:::..  (   ,:  `  :   )  :
:          :\`  /:::.. \/ , '  `.   |  /   |
|  \       ;   /:::.. _/       /'\  \      ;
:      )  /\ ,')_,..  / |        |\    /  /
 \       (|__) ' ={ `'     ,/    | `..__,'
  : `  ,-'`     _,'       '      |
  |   '  ,-  ,-'  \              ;
  \         /        |     /    /
   `.____.-'\        '          \ SSt
------------------------------------------------
    """)

    cow = (r"""
              (      )
              ~(^^^^)~
               ) @@ \~_          |\
              /     | \        \~ /
             ( 0  0  ) \        | |
              ---___/~  \       | |
               /'__/ |   ~-_____/ |
o          _   ~----~      ___---~
  O       //     |         |
         ((~\  _|         -|
   o  O //-_ \/ |        ~  |
        ^   \_ /         ~  |
               |          ~ |
               |     /     ~ |
               |     (       |
                \     \      /\
               / -_____-\   \ ~~-*
               |  /       \  \
               / /         / /
             /~  |       /~  |
             ~~~~        ~~~~
    """)
    pig = (r"""
       _                    _
     ,':`.    ,-------.   ,' `.
    ;:::::`,='   ,--.  `,'.    `.
   /:::/(,:__`    ___      )     \______
  ;:::::/( O )  ,' O )    /      /      `-.
 ;:::::( _`-'  ,'---:.   /      /          `.
 `-,---:-. `.         ` (      /  .:::.    .::.
  /_   _`.`      `._     \   _/   :::::   ;:::::
 /(_) (_) )       //--.   `-'    ::::'   :::::::.
(        / _____,' ;   `      )  ::::    ::::::::)
 `.____,' (  _,-. /          /    `:::    `::::: \\,=.
  :        \(    /          /                   /())
   \        `---'         ,'    .::.           /
    `-.     `---'              :::::          /
       `--.      __,'         ;:::;      |   (
           `----<______.- _,  `::'     _,|    |
                      ) \<        |_,-)  /`.  |
                     /   /----(    :  | (  | :
     -hrr-          /  ,'      \   | / ,'  | |
                  ,' ,'         \  \`^"   ,' ;
                 / ,/            \  \    `^"
                /)'               \^'
    """)

    chicken = (r"""
     _         ;-.-._
  .-" "-.       \.  _{
 /       \      /   o )_
;         |    ;  ,__(_<`
|        /     |     \()
|  /`\  (      |      ;
 \ \ |   '-..-';      |\
  '.;|   ,_ _.= \    /`|
     \  '.       '-'   |
      \   '=.         /
       '.     /     .'
         \  .'---';`
    jgs  | /  `.  |
        _||     `\\
       ` -.'-- .-'_'--.
           `"      `--
------------------------------------------------
    """)

    sheep = (r""" 
    ."'=-,     ,.,.,_
   (_____ )."=`      `"=,
  ./_ _  \`\             `;..
 / (o(o) |\=\              ; `;
(_/|     | \ |             ;`"`
   |     |  `             ;
   \ ..  /`,_          _.'
    `---'   `#"#""'"#'#^
             # #    # #
             # #    # #
             # #    # #
             # #    # #
             # #    # #
       jgs  /#|#\  /#|#\
            `"`"`  `"`"`  
------------------------------------------------
    """)

    animal_ascii = [cow, chicken, sheep, pig]
    random_animal = random.choice(animal_ascii)
    def show_bal():
        print(f"Your balance is ${balance}")

    print("------------------------------------------------")
    print("welcome to nicole's farm simulator!!")
    time.sleep(times)
    print("")
    print("")
    print("Nicole: Hi! I'm Nicole: ")
    time.sleep(1)
    lines = nicole.splitlines()
    for line in lines:
        print(line)
        time.sleep(0.2)
    time.sleep(1)

    name = input("Nicole: heya farmer! What's your first name?: ")
    while name.isalpha() == False: 
        print("not a valid response. please only use letters.")
        name = input("Nicole: heya farmer! What's your first name?: ")
    print(f"Hello {name.capitalize()}!")

    #beginner items
    time.sleep(times)
    print(" ")
    print("Nicole: okay to get started... Take this.")
    time.sleep(1)
    show_seed()
    time.sleep(1)
    print("You have gained some wheat seeds") 


    show_plow()
    time.sleep(times)
    print("You have gained a wooden plow")

    time.sleep(times)
    print(" ")
    tools.append("wooden plow")
    seeds.append("wheat")

    #actions
    in_actions = True
    while in_actions: 

        time.sleep(times)
        #WIP REBIRTH SYSTEM

#        if "emerald plow" in tools:
#            if balance > 30000: 
#                print("Congrats! You can rebirth now!")
#                time.sleep(1)
#                print("If you rebirth, a x1.5 plow multiplier will be added!")
#                rebirth = input("Would you like to rebirth?: ")
#                if rebirth in positive_answers: 
#                    print("Okay!")
#                    time.sleep(2)
#                    print("clearing all stats...")


        
        print("")
        print("------actions-------")
        print("1. Go to plot editor")
        print("2. Do some farming")
        print("3. Go to Store")
        print("4. Check stats")
        print("5. Quit")
        if not animals == []: 
            print("6. Go to the butchery")
        print("---------------------")
        print(" ")
        time.sleep(times)
        action_result = input("What would you like to do?: ")
        if action_result not in ["1", "2", "3", "4", "5", "6"]:
            print("That is not a valid response. Choose a number please.")

        elif action_result == "6": 
            print("Taking you to the butchery...")
            time.sleep(3)
            show_train()
            print("")

            butcher_lines = butcher.splitlines()
            for x in butcher_lines: 
                print(x)
                time.sleep(0.2)

            time.sleep(3)
            print("welcome to the butchery!!")

            in_butchery = True
            while in_butchery: 
                print("")
                print("-------Butchery-------")
                print("1. Butchery Editor")
                print("2. Go to Slaughter House")
                print("3. Butcher Store")
                print("4. Return to actions")
                print("-----------------------")
                time.sleep(times)
                butchery_response = input("What would you like to do?: ")
                
                if butchery_response == "4":
                    print("returning to actions....")
                    time.sleep(times)
                    in_butchery = False
                
                elif butchery_response == "1":
                    time.sleep(times)
                    print("....going to butchery editor....")
                    in_butchery_editor = True
                    while in_butchery_editor:
                        time.sleep(times)
                        print("")
                        print("This is all the fencing you have: " + " ".join(fence))
                        print("-------Butchery Editor--------")
                        print("1. Breed animals")
                        print("2. Expand fence gate")
                        print("3. Place animals on farm")
                        print("4. Return to Butchery")
                        print("5. Remove animals from farm")
                        print("------------------------------")

                        print(" ")
                        animal_counts = Counter(placed_animals)
                        butchery_editor_response = input("What would you like to do?: ")

                        
                        if butchery_editor_response == "1":
                            if "wheat" not in crops: 
                                print("You need wheat in order to breed animals!")
                                time.sleep(2)

                            elif breeding_gem == False: 
                                print("You need a breeding gem in order to breed animals.")
                                time.sleep(2)

                            else: 
                                time.sleep(1)
                                print("Your placed animals are: '" + " ".join(placed_animals) + "'")
                                time.sleep(2)
                                can_breed = any(count >= 2 for count in animal_counts.values())
                                if not can_breed:
                                    print("You do not have enough animals placed down to breed. You need atleast two of the same type.")
                                else: 
                                    time.sleep(times)
                                    animal_breeding = input("Which animals would you like to breed? (You can only breed 2 of the same animal): ").lower()

                                
                                    if animal_counts[animal_breeding] >= 2:

                                        time.sleep(times)
                                        print(f"Success! You bred two {animal_breeding}s.")
                                        time.sleep(times)
                                        print(" ")

                                        animals.append(animal_breeding)

                                        print("Your animals are now: '" + " ".join(animals) + "'")
                                        crops.remove("wheat")
                                        print("Your crops are now: '" + " ".join(crops) + "'")
                                        time.sleep(2)

                                        if breeding_gem == True: 
                                            breeding_gem_durability -= 1
                                            if breeding_gem_durability <= 0:
                                                breeding_gem = False

                                        time.sleep(1)

                                        print(f"Your breeding gem durability is now: {breeding_gem_durability}")
                                        

                                    
                                    else:
                                        print(f"You don't have enough {animal_breeding}s to breed!")

                        if butchery_editor_response == "5": 
                            in_removal_place = True
                            while in_removal_place: 
                                print("Here are your placed animals: '" + " ".join(placed_animals) + "'")
                                print("Here are your non placed animals: '" + " ".join(animals) + "'")
                                remove_placed_animal = input("Which one would you like to remove?: ").lower()
                                if remove_placed_animal not in placed_animals: 
                                    print("You do not have that animal placed down. Please try again. ")
                                elif remove_placed_animal in placed_animals: 
                                    print("...removing animal...")
                                    time.sleep(2)
                                    placed_animals.remove(remove_placed_animal)
                                    animals.append(remove_placed_animal)
                                    fence_index2 = fence.index("▣")
                                    fence[fence_index2] = "⛶"
                                    print(" ")
                                    print("Complete!")

                                    
                                    


                    
                        if butchery_editor_response == "3":
                            in_animal_placement = True
                            
                            while in_animal_placement: 
                                print("Your animals are: '" + " ".join(animals) + "'")
                                
                                if "⛶" not in fence: 
                                    print("you do not have enough room to put another animal down.")
                                    in_animal_placement = False
                                else: 
                                    animal_placement = input("What animal would you like to place down?: ").lower()

                                    if animal_placement not in animals: 
                                        print("You do not own that animal. Please buy it from the shop!")

                                    elif animal_placement in animals: 
                                        animals.remove(animal_placement)
                                        placed_animals.append(animal_placement)
                                        fence_index = fence.index("⛶")
                                        fence[fence_index] = "▣"
                                        time.sleep(times)
                                        print("Fencing complete!")
                                        print(" ")

                                        #⛶⛶⛶⛶⛶
                                        #▣▣▣▣▣

                                    else:
                                        print("invalid. Try again.")


                            

                    
                        elif butchery_editor_response == "2":
                            in_fence_buying = True
                            while in_fence_buying:
                                show_bal()
                                print(" ")
                                print("Fencing - $2000")
                                time.sleep(times)
                                fence_buying = input("Would you like to buy more fencing?: ").lower()
                                if fence_buying in positive_answers: 
                                    if balance < 2000: 
                                        print("you do not have enough money to buy a fence.")
                                    elif balance >= 2000: 
                                        fence.append("⛶")
                                        time.sleep(times)
                                        print("Fence added!")
                                        balance -= 2000
                                if fence_buying in negative_answers:
                                    print("returning to page...")
                                    time.sleep(times)
                                    in_fence_buying = False
                                


                        elif butchery_editor_response == "4": 
                            print("going to back to butchery...")
                            time.sleep(2)
                            in_butchery_editor = False
                            

                elif butchery_response == "2":
                    # Slaughter House
                    print("going to slaughter house...")
                    show_train()
                    time.sleep(time)
                    for line in random_animal.splitlines():
                        print(line)
                        time.sleep(0.1)
                    time.sleep(time)
                    print("You have arrived at the slaughter house!")
                    in_slaughter_house = True
                    while in_slaughter_house: 
                        print("")
                        
                        if animals == []:
                            print("You do not have any animals to slaughter!")
                            in_slaughter_house = False
                        else: 
                            print("---------slaughter house---------")
                            print("Here are your animals: '" + " ".join(animals) + "'")
                            print("Here are your meats: '" + " ".join(murked_animals) + "'")
                            time.sleep(2)
                            murdered_animal = input("What animal would you like to kill").lower()
                            slaughtered_animals = {
                                "cow": "beef",
                                "pig": "pork",
                                "chicken": "chicken",
                                "sheep": "lamb"
                            }
                            if murdered_animal in slaughtered_animals: 
                                chosen_meat = slaughtered_animals[murdered_animal] 
                                print(f"Your have just slaughtered your {murdered_animal}!") 
                                animals.remove(murdered_animal)   
                                time.sleep(2)
                                print(f"You have just gained some {chosen_meat}") 
                                murked_animals.append(chosen_meat)
                            # elif seed_buying in seed_buy:  
                             # chosen_seed, chosen_seed_price = seed_buy[seed_buying]
                            
                        
                
                elif butchery_response == "3":
                    in_butcher_store = True
                    while in_butcher_store: 
                        #butcher store
                        print(" ")
                        if chosen_meat == []:
                            print("you do not have any meat! Please go to the slaughter house and come back! ")
                        else: 
                            butcher_store = { 
                                "1": ("beef", 5000),
                                "2": ("pork", 12500),
                                "3": ("chicken", 20000),
                                "4": ("lamb", 45000),
                            }
                            time.sleep(times)
                            print("your meat include: '" + " ".join(murked_animals) + "'")
                            print(" ")
                            print("-----------meat selling-----------")
                            for num, (meat, price) in butcher_store.items():
                                print(f"[{num}] {meat}: ${price}")
                            print("[5] return to butchery")
                            print("----------------------------------")
                            time.sleep(times)
                            meat_selling = input("What meat would you like to sell?: ").lower()
                            if meat_selling == "5": 
                                time.sleep(times)
                                print("...returning to butchery...")
                                time.sleep(2)
                                in_butcher_store = False

                            elif meat_selling in butcher_store: 
                                meat_chose, meat_price = butcher_store[meat_selling]
                                if meat_price > balance: 
                                    print("You do not have enough money to buy that.")
                                elif meat_price <= balance:
                                    print(f"...selling {meat_chose}....")
                                    time.sleep(times)
                                    balance += meat_price
                                    murked_animals.remove(meat_chose)
                            




                
                else: 
                    print("Invalid response. Try again.")


        elif action_result == "1": 
            print(" ")
            show_plot()

            time.sleep(times)
            In_farm_editor = True
            
            while In_farm_editor: 
                print(" ")
                print("----farm editor----")
                print("1. Expand plot")
                print("2. Place seeds down")
                print("3. Return to Actions")
                print("--------------------")
                print(" ")
                farm_editor_result = input("what would you like to do?: ")
                
                if farm_editor_result not in ["1", "2", "3"]:
                    print("That is not a valid response! Choose a number please!")
                
                elif farm_editor_result == "3": 
                    print("....returning to actions.....")
                    time.sleep(times)
                    In_farm_editor = False
                
                elif farm_editor_result == "1":
                    farm_expand_plot = True
                    
                    while farm_expand_plot: 
                        print("1. Expand plot one meter -- $1000")
                        expand_plot = input("Would you like to buy a plot?: ").lower()
                        
                        while expand_plot not in valid_answers:
                            print("Not a valid response.") 
                            expand_plot = input("Would you like to buy a plot?: ")
                        
                        if expand_plot.lower() in positive_answers: 
                            
                            if balance < 1000: 
                                print("you do not have enough money.")
                                farm_expand_plot = False
                            
                            elif balance >= 1000: 
                                balance -= 1000
                                plots.append("□")
                                print("You have just bought another plot!")
                        
                        elif expand_plot.lower() in negative_answers: 
                            print("sending you back....")
                            time.sleep(times)
                            farm_expand_plot = False
                
                elif farm_editor_result == "2": 
                    placing_crops = True
                    while placing_crops: 
                        time.sleep(times)
                    

                        print("Nicole: Okay so your seeds are: '"+ " ".join(seeds) + "'")
                        time.sleep(times)
                        
                        placing_crops_result = input("Which seed would you like to place? (q to quit) ")
                        
                        if plots.count("□") <= 0:
                            print("you do not have enough empty plots to plant more seeds.")
                            placing_crops = False
                        
                        else: 
                            
                            if placing_crops_result.lower() in seeds: 
                                print("The seed was placed!")
                                empty_index = plots.index("□") 
                                plots[empty_index] = "▩"  
                                time.sleep(times)
                                show_plot()
                                seeds.remove(placing_crops_result.lower())
                                crops_seed.append(placing_crops_result.lower())
                            
                            elif placing_crops_result.lower() == "q":
                                print("....returning.....")
                                time.sleep(times)
                                placing_crops = False
                            
                            else: 
                                print("you do not have that crop. Please try again")
        

        elif action_result == "4":
            in_balance = True
            while in_balance:
                show_bal()
                time.sleep(2)
                print("")
                print("your crops include: '" + " ".join(crops) + "'")
                print("")
                time.sleep(2)
                print(f"your plow durability is: {plow_durability}")
                print("")
                time.sleep(2)
                if breeding_gem == True: 
                    print(f"your breeding gem durability is: {breeding_gem_durability}")
                    print("")
                time.sleep(2)
                print("your seeds include: '" + " ".join(seeds) + "'")
                print("")
                time.sleep(2)
                print("your animals include: '" + " ".join(animals) + "'")
                print("")
                time.sleep(2)
                print("your meat include: '" + " ".join(murked_animals) +"'")
                print("")
                time.sleep(2)
                print(f"Your plow multiplier is {plow_multiplier}")
                print("")
                

                time.sleep(1)
                bal_return = input("Would you like to return to the actions page?: ").lower()

                if bal_return not in valid_answers:
                    print("Invalid response!")

                elif bal_return in positive_answers:
                    print("....returning....")
                    time.sleep(times)
                    in_balance = False

                elif bal_return in negative_answers:
                    print("....too bad... returning....")
                    time.sleep(times)
                    in_balance = False

        
        elif action_result == "2": 
            farming = True
            while farming:


                if "▩" not in plots: 
                    print("You do not have any plots that have crops in them.")
                    show_plot()
                    time.sleep(times)
                    print("....returning to actions....")
                    farming = False


                elif "▩" in plots: 
                    print("Nicole: Your tools include: '"+ " ".join(tools)+"'")
                    time.sleep(times)
                    tool_use = input("which tool would you like to use? (q to quit): ").lower()

                    if tool_use == "q": 
                        print("....returning to actions....")
                        farming = False

                    
                    elif tool_use.lower() in tools: 
                        if tool_use.lower() in ["wooden plow", "iron plow", "diamond plow", "emerald plow", "stone plow"]:
                            print(f"{tool_use} is being used..." )
                            time.sleep(2)
                            # add ascii
                            time.sleep(4)
                            plow_durability -= 1 
                            if plow_durability <= 0: 
                                print("your plow has ran out of durability")
                                tools.remove(tool_use.lower())
                                plots_index = plots.index("▩")
                                plots[plots_index] = "□"
                                time.sleep(times)
                                crops.append(crops_seed[0])
                                del crops_seed[0]
                                print("Your crops are now: '" + " ".join(crops) + "'")
                            else: 
                                print(f"The plow durability is now {plow_durability}")
                                plots_index = plots.index("▩")
                                plots[plots_index] = "□"
                                time.sleep(times)
                                crops.append(crops_seed[0])
                                del crops_seed[0]
                                print("Your crops are now: '" + " ".join(crops) + "'")
                                print("")
                    else:
                        print("You do not have that tool.")
                        tool_use = input("which tool would you like to use? (q to quit): ")
                    

        elif action_result == "3":
            # in store
            in_store = True
            while in_store: 
                show_train()
                time.sleep(3)
                print("You have arrived at the store!")
                print("")
                print("")
                store_lines = store.splitlines()
                for store_line in store_lines:
                    print(store_line)
                    time.sleep(0.2)
                print("")
                print("")
                time.sleep(times)
                print("  ")
                print("-----store-----")
                print("1. Buy farm tools")
                print("2. Buy farm animals")
                print("3. Buy crop seeds")
                print("4. Sell your crops")
                print("5. Return to Actions")
                print("----------------")
                print(" ")
                time.sleep(times)
                store_options = input("What would you like to do?: ") 
                if store_options not in ["1", "2", "3", "4", "5"]:
                    print("Invalid response please try again")
                elif store_options == "2":
                    #continued here
                    # animal, price
                    in_buying_farm_animals = True
                    while in_buying_farm_animals: 
                        farm_animals = { 
                            "1": ("cow", 3500),
                            "2": ("pig", 10000),
                            "3": ("chicken", 15000),
                            "4": ("sheep", 30000)
                    
                        }

                        time.sleep(times)
                        print("-----------animals-----------")
                        for number, (animal_name, animal_cost) in farm_animals.items():
                            print(f"[{number}] {animal_name}: ${animal_cost}")
                        print("[5] return to store")
                        print("[6] breeding gem: $100")
                        print("------------------------------")
                        time.sleep(times)
                          
                        animal_buy = input("What animal would you like to buy?: ")
                        if animal_buy == "5": 
                            print("returning.....")
                            in_buying_farm_animals = False
                        

                        elif animal_buy == "6":
                            if 100 > balance:
                                print("you do not have enough money!")
                            elif 100 <= balance: 
                                if breeding_gem == True:
                                    breeding_gem_sure = True
                                    while breeding_gem_sure: 
                                        gem_sure = input("You already have a breeding gem. Are you sure you want to replace it?: ")
                                        if gem_sure in negative_answers:
                                            print("returning...")
                                            time.sleep(1)
                                            breeding_gem_sure = False
                                            
                                        elif gem_sure in positive_answers: 
                                            time.sleep(1)
                                            print(f"buying the breeding gem...")
                                            time.sleep(1)
                                            balance -= 100 
                                            breeding_gem = True
                                            breeding_gem_durability = 5
                                            breeding_gem_sure = False
                                        else:   
                                            print("That is not a valid response.")
                                elif breeding_gem == False: 
                                    time.sleep(1)
                                    print(f"buying the breeding gem...")
                                    time.sleep(1)
                                    balance -= 100 
                                    breeding_gem = True
                                    breeding_gem_durability = 5
                        
                                    

                        elif animal_buy in farm_animals: 
                            chosen_animal, chosen_price = farm_animals[animal_buy]
                            
                            if chosen_price > balance: 
                                print("you do not have enough money!")
                            elif chosen_price <= balance:
                                time.sleep(1)
                                print(f"...buying the {chosen_animal}...")
                                time.sleep(1)
                                animals.append(chosen_animal)
                                balance -= chosen_price
                                print(f"your balance is now ${balance}")
                                time.sleep(1)
                                print("Your animals include: '" + " ".join(animals) + "'")
                        else: 
                            print("input a valid response please.")
                                
                elif store_options == "3":
                    in_seed_buy = True
                    while in_seed_buy: 
                        print("Your seeds include: '" + " ".join(seeds) + "'")
                        show_bal()
                        seed_buy = {
                            "1": ("Wheat", 35),
                            "2": ("Carrot", 50),
                            "3": ("Pumpkin", 95),
                            "4": ("Watermelon", 105),
                            "5": ("Orange", 125),
                            "6": ("Strawberry", 170),
                            "7": ("Apple", 250),
                            "8": ("Banana", 300),
                            "9": ("Pear", 375),
                            "10": ("Lemon", 400),
                            "11": ("Lime", 555),
                            "12": ("Dragonfruit", 600),
                            "13": ("Locust", 650),
                            "14": ("Lychee", 700),
                            "15": ("Grape", 800)
                        }

                        print("-------------seed buying-------------")
                        for number, (seed_name, seed_cost) in seed_buy.items():
                            print(f"[{number}] {seed_name} seed: ${seed_cost}")
                            time.sleep(.1)
                        print("[16] return to store")
                        print("-------------------------------------")
                        seed_buying = input("Which seed would you like to buy?: ")
                        if seed_buying == "16":
                            print("...returning...")
                            in_seed_buy = False

                        elif seed_buying in seed_buy:  
                            chosen_seed, chosen_seed_price = seed_buy[seed_buying]
                            if chosen_seed_price > balance:
                                print("You do not have enough money.")
                            elif chosen_seed_price <= balance:
                                time.sleep(2)
                                print(f"...buying the {chosen_seed.lower()} seed....")
                                balance -= chosen_seed_price
                                seeds.append(chosen_seed.lower())
                                print(f"You have gained a {chosen_seed.capitalize()} seed!")
                        else:
                            print("invalid response. please try again")


                elif store_options == "5":
                    print("...returning...")
                    in_store = False
                elif store_options == "1":
                    buying_farm_tools = True
                    while buying_farm_tools: 
                        time.sleep(times)
                        farm_shop  = {
                            "1": ("wooden plow", 100, 10, 1),
                            "2": ("stone plow", 1000, 20, 2),
                            "3": ("iron plow", 5000, 50, 4),
                            "4": ("diamond plow", 10000, 100, 8),
                            "5": ("emerald plow", 25000, 200, 15),
                        }
                        print("")
                        print("Here are the avaliable farm tools that you can buy: ")
                        print("-----------tools-----------")
                        print("1. Wooden Plow - $100")
                        print("2. Stone Plow - $1000" )
                        print("3. Iron Plow - $5000")
                        print("4. Diamond Plow - $10000")
                        print("5. Emerald Plow - $25000")
                        print("6. Go back to store")
                        print("----------------------------")
                        tool_buying = input("Which tool would you like to buy?: ").lower()
                        if tool_buying not in ["1", "2", "3", "4", "5", "6"]: 
                            print("Not a valid response. Please enter a valid number.")
                        elif tool_buying in ["1", "2", "3", "4", "5"]:
                            item_name, item_cost, plow_durability, plow_multiplier = farm_shop[tool_buying]
                            if tools != []: 
                                    print(f"You already have: '{' '.join(tools)}'")
                                    tool_buying_sure = input("Are you sure you want to replace it?: ").lower().strip()

                                    if tool_buying_sure in negative_answers: 
                                        print("sending back...")
                                        buying_farm_tools = False
                                    elif tool_buying_sure in positive_answers: 
                                        tools.clear()
                            if tools == []: 
                                if balance >= item_cost: 
                                    print(f"You have bought the {item_name}!")
                                    print(f"The durability is {plow_durability}!")
                                    print(f"The crop multiplier is {plow_multiplier}!")
                                    tools.append(item_name)
                                    balance -= item_cost
                                    buying_farm_tools = False 
                                else:
                                    print(f"You are too poor to buy the {item_name}.")
                                    buying_farm_tools = False
                        elif tool_buying == "6": 
                            buying_farm_tools = False
                
                elif store_options == "4":
                    in_crop_sell = True
                    while in_crop_sell: 
                        print("Your crops include: '" + " ".join(crops) + "'")
                        crop_sell = {
                            "1": ("Wheat", 50),
                            "2": ("Carrot", 75),
                            "3": ("Pumpkin", 120),
                            "4": ("Watermelon", 155),
                            "5": ("Orange", 255),
                            "6": ("Strawberry", 300),
                            "7": ("Apple", 325),
                            "8": ("Banana", 390),
                            "9": ("Pear", 515),
                            "10": ("Lemon", 600),
                            "11": ("Lime", 715),
                            "12": ("Dragonfruit", 800),
                            "13": ("Locust", 950),
                            "14": ("Lychee", 1125),
                            "15": ("Grapes", 1500)
                        }
                        
                        print("-------------crop selling--------------")
                        for number, (crop_name, crop_cost) in crop_sell.items():
                            print(f"[{number}] {crop_name}: ${crop_cost}")
                            time.sleep(.1)
                        print("[16] return to store")
                        print("----------------------------------------")

                        crop_sell_check = input("which crop would you like to sell?: ").strip()
                        if crop_sell_check == "16":
                            in_crop_sell = False
                    
                        elif crop_sell_check in crop_sell:
                            chosen_crop, chosen_cost = crop_sell[crop_sell_check]

                            if chosen_crop.lower() not in crops: 
                                print("you do not have that crop!")
                            elif chosen_crop.lower() in crops: 
                                print(f"selling {chosen_crop}...") 
                                time.sleep(1)
                                print(f"multiplying by crop multiplier.....")
                                total_cost = chosen_cost * plow_multiplier 
                                time.sleep(1)
                                print(f"{chosen_cost} * {plow_multiplier} = {total_cost}")
                                print(f"adding {total_cost}....")
                                balance += chosen_cost * plow_multiplier

                                crops.remove(chosen_crop.lower())
                                time.sleep(2)
                                print(f"your balance is now ${balance}")

                        else: 
                            print("invalid. Please try again. Enter a valid number!")

        elif action_result == "5": 
            leaving = True
            while leaving: 
                leave_sure = input("are you sure you want to quit the game?: ")
                if leave_sure.lower() in negative_answers: 
                    print("Okay! returning...")
                    leaving = False
                elif leave_sure.lower() in positive_answers:
                    leave_sure_2 = input("Noooo.... Are you sure?: ").lower()
                    if leave_sure_2 in negative_answers: 
                        print("Okay! returning...")
                        leaving = False
                    elif leave_sure_2 in positive_answers: 
                            is_running = False
                            leaving = False
                            in_actions = False
                            print("Thanks for playing!")