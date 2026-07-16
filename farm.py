#farm simulator
import time, sys, math
#https://www.alt-codes.net/square-symbols

is_running = True
tools = []
seeds = ["strawberry", "orange"]
crops = []
crops_seed = []
animals = []
plots = ["□", "□"]
balance = 1000000
times = 0
plow_durability = 5
plow_multiplier = 1
positive_answers = ["yes", "sure", "ofc", "mhm", "yeah", "y", "ye", "q", "ok", "k", "yar"]
negative_answers = ["no", "nope", "nah", "nop", "n", "never", "na"]
valid_answers = set(positive_answers + negative_answers)
# □□□□
#▩▩▩▩▩
    
    #welcome screen
while is_running:
    
    def show_plot():
        print("Your current plot is: ")
        for plot in plots: 
            print(plot, end=" ")
        print(" ")

        
    print("welcome to nicole's farm simulator!!")
    time.sleep(times)
    name = input("Nicole: heya farmer! What's your first name?: ")
    while name.isalpha() == False: 
        print("not a valid response. please only use letters.")
        name = input("Nicole: heya farmer! What's your first name?: ")
    print(f"Hello {name.capitalize()}!")

    #beginner items
    time.sleep(times)
    print(" ")
    print("Nicole: okay to get started... Take this.")
    print("You have gained some wheat seeds") 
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
        print("------actions-------")
        print("1. Go to plot editor")
        print("2. Do some Farming")
        print("3. Go to Store")
        print("4. Quit")
        print("---------------------")
        print(" ")
        time.sleep(times)
        action_result = input("What would you like to do?: ")
        if action_result not in ["1", "2", "3", "4"]:
            print("That is not a valid response. Choose a number please.")
        elif action_result == "1": 
            print(" ")
            show_plot()

            time.sleep(times)
            In_farm_editor = True
            while In_farm_editor: 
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
                    In_farm_editor = False
                    print("....returning to actions.....")
                    time.sleep(times)
                elif farm_editor_result == "1":
                    farm_expand_plot = True
                    while farm_expand_plot: 
                        print("1. Expand plot one meter -- $1000")
                        expand_plot = input("Would you like to buy a plot?: ")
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
                            time.sleep(4)
                            plow_durability -= 1 
                            if plow_durability <= 0: 
                                print("your plow has ran out of durability")
                                tools.remove(tool_use.lower())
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
                elif store_options == "5":
                    print("...returning...")
                    in_store = False
                elif store_options == "1":
                    buying_farm_tools = True
                    while buying_farm_tools: 
                        time.sleep(times)
                        farm_shop  = {
                            "1": ("wooden plow", 100, 5, 1),
                            "2": ("stone plow", 1000, 10, 2),
                            "3": ("iron plow", 5000, 50, 4),
                            "4": ("diamond plow", 10000, 100, 8),
                            "5": ("emerald plow", 25000, 200, 15),
                        }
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
                            "3": ("Pumpkin", 100),
                            "4": ("Watermelon", 115),
                            "5": ("Orange", 165),
                            "6": ("Strawberry", 200),
                            "7": ("Apple", 275),
                            "8": ("Banana", 350),
                            "9": ("Pear", 415),
                            "10": ("Lemon", 500),
                            "11": ("Lime", 615),
                            "12": ("Dragonfruit", 800),
                            "13": ("Locust", 850),
                            "14": ("Lychee", 925),
                            "15": ("Grapes", 1000)
                        }
                        
                        print("-------------crop selling--------------")
                        for number, (crop_name, crop_cost) in crop_sell.items():
                            print(f"[{number}] {crop_name}: ${crop_cost}")
                        print("[16] return to actions")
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
        elif action_result == "4": 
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
        

