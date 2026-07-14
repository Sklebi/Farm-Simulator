#farm simulator
import time, sys, math
#https://www.alt-codes.net/square-symbols

is_running = True
tools = []
crops = []
animals = []
plots = ["□", "□"]
balance = 10000
times = 0
positive_answers = ["yes", "sure", "ofc", "mhm", "yeah", "y", "ye"]
negative_answers = ["no", "nope", "nah", "nop", "n", "never", "na"]
valid_answers = set(positive_answers + negative_answers)
# □□□□
    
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
    print(f"Hello {name}!")

    #beginner items
    time.sleep(times)
    print(" ")
    print("Nicole: okay to get started... Take this.")
    print("You have gained some wheat") 
    time.sleep(times)
    print("You have gained a plow")
    time.sleep(times)
    print(" ")
    tools.append("plow")
    crops.append("wheat")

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
            print("That is not a valid response. Choose one of the valid responses.")
        elif action_result == "1": 
            print(" ")
            show_plot()

            time.sleep(times)
            In_farm_editor = True
            while In_farm_editor: 
                print("----farm editor----")
                print("1. Expand plot")
                print("2. Place crops down")
                print("3. Return to Actions")
                print("--------------------")
                print(" ")
                farm_editor_result = input("what would you like to do?: ")
                if farm_editor_result not in ["1", "2", "3"]:
                    print("That is not a valid response!")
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
                        if expand_plot in positive_answers: 
                            if balance < 1000: 
                                print("you do not have enough money.")
                                farm_expand_plot = False
                            elif balance >= 1000: 
                                balance -= 1000
                                plots.append("□")
                                print("You have just bought another plot!")
                        elif expand_plot in negative_answers: 
                            print("sending you back....")
                            time.sleep(times)
                            farm_expand_plot = False
                elif farm_editor_result == "2": 
                    placing_crops = True
                    while placing_crops: 
                        time.sleep(times)
                        show_plot()

                        print("Nicole: Okay so your crops are: '"+ " ".join(crops) + "'")
                        time.sleep(times)
                        
                        placing_crops_result = input("Would you like to place your crops?: ")
                        if placing_crops_result not in valid_answers: 
                            print("That is not a valid response")
                        

        elif action_result == "2": 
            pass
        elif action_result == "3":
            # in store
            in_store = True
            while in_store: 
                time.sleep(times)
                print("  ")
                print("-----store-----")
                print("1. Buy farm tools")
                print("2. Buy farm animals")
                print("3. Buy farm crops")
                print("----------------")
                print(" ")
                time.sleep(times)
                store_options = input("What would you like to do?: ") 
        elif action_result == "4": 
            is_running = False
            print("Thanks for playing!")
        

