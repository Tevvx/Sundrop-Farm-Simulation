# Game variables
game_vars = {
    'day': 1,
    'energy': 10,
    'money': 20,
    'bag': {},
}

seed_list = ['LET', 'POT', 'CAU']
seeds = {
    'LET': {'name': 'Lettuce',
            'price': 2,
            'growth_time': 2,
            'crop_price': 3
            },

    'POT': {'name': 'Potato',
            'price': 3,
            'growth_time': 3,
            'crop_price': 6
            },

    'CAU': {'name': 'Cauliflower',
            'price': 5,
            'growth_time': 6,
            'crop_price': 14
            },
}

farm = [ [None, None, None, None, None],
         [None, None, None, None, None],
         [None, None, 'House', None, None],
         [None, None, None, None, None],
         [None, None, None, None, None] ]

#reformat the farm
for i in farm:
    for v in range(len(i)):
        if i[v] == None:
            i[v] = ["   ","   ","   "]

        else:
            i[v] = ["HSE", " X ", "   "]

position_index = [0, 0]
#-----------------------------------------------------------------------
# in_town(game_vars)
#
#    Shows the menu of Albatross Town and returns the player's choice
#    Players can
#      1) Visit the shop to buy seeds
#      2) Visit the farm to plant seeds and harvest crops
#      3) End the day, resetting Energy to 10 and allowing crops to grow
#
#      9) Save the game to file
#      0) Exit the game (without saving)
#-----------------------------------------------------------------------
def in_town():
    print('You are in Albatross Town.')
    print('-' * 30)
    print('1) Visit Shop')
    print('2) Visit Farm')
    print('3) End Day')
    print()
    print('9) Save Game')
    print('0) Exit Game')
    print('-' * 30)

#----------------------------------------------------------------------
# in_shop(game_vars)
#
#    Shows the menu of the seed shop, and allows players to buy seeds
#    Seeds can be bought if player has enough money
#    Ends when player selects to leave the shop
#----------------------------------------------------------------------
def in_shop(game_vars, seeds):
    print('Welcome to Pierce\'s Seed Shop!')
    while True:
        show_stats(game_vars)
        print('What do you wish to buy?')
        print(f'{'Seed':15} {'Price':6} {'Days to Grow':^15} {'Crop Price'}')
        print(f'{'-' * 47}')
        # This is to show the order/sequence of crops available in the shop.
        n = 1
        for seed in seeds:
            print(f'{n})  {seeds[seed].get('name'):11} {seeds[seed].get('price'):^6} {seeds[seed].get('growth_time'):8} {seeds[seed].get('crop_price'):>12}')
            n += 1 

        print()
        print('0) Leave')
        print(f'{'-' * 47}')
        option = int(input('Your choice? '))
        if option == 0:
            break
        #Check if the user puts in the correct number
        elif option > 3 or option < 0:
            print('Invalid option. Please retry again.')
            continue
        else:
            #Checking the total amount of seeds in the user's seed bag
            total_seedsInBag = 0
            for each in game_vars['bag']:
                total_seedsInBag += int(game_vars['bag'].get(each))
            if total_seedsInBag >= 10:
                print('Sorry you can\'t buy anymore seeds as your seed bag is already filled.:(')
                continue
            print(f'You have ${game_vars['money']}')
            num_of_seeds = int(input('How many do you wish to buy? '))
            total_price = num_of_seeds * int(seeds[seed_list[option - 1]].get('price'))
            if int(game_vars['money']) < total_price:
                print('You can\'t afford that!')

            elif (num_of_seeds + total_seedsInBag) > 10:
                print('You are not allowed ot exceed your seed bag limit.')

            else:
                print(f'You bought {num_of_seeds} {seeds[seed_list[option - 1]].get('name')} seeds for ${total_price}.')
                money_left = int(game_vars['money']) - total_price
                game_vars['money'] = money_left
                #If the seed has already been bought from the user, the num of seeds will be added on to the exisiting value
                if seed_list[option - 1] in game_vars['bag']:
                    game_vars['bag'][seed_list[option - 1]] += num_of_seeds

                else:
                    game_vars['bag'][seed_list[option - 1]] = num_of_seeds



#----------------------------------------------------------------------
# draw_farm(farm, farmer_row, farmer_col)
#
#    Draws the farm
#    Each space on the farm has 3 rows:
#      TOP ROW:
#        - If a seed is planted there, shows the crop's abbreviation
#        - If it is the house at (2,2), shows 'HSE'
#        - Blank otherwise
#      MIDDLE ROW:
#        - If the player is there, shows X
#        - Blank otherwise
#      BOTTOM ROW:
#        - If a seed is planted there, shows the number of turns before
#          it can be harvested
#        - Blank otherwise
#----------------------------------------------------------------------
def draw_farm(farm):
    for each in farm:
        print(f'+-----' * 5 + "+")
        for n in range(3):
            for x in each:
                    print(f'| {x[n]} ', end = '')

            print("|")
    print(f'+-----' * 5 + "+")

#----------------------------------------------------------------------
# in_farm(game_vars, farm))
#
#    Handles the actions on the farm. Player starts at (2,2), at the
#      farmhouse.
#
#    Possible actions:
#    W, A, S, D - Moves the player
#      - Will show error message if attempting to move off the edge
#      - If move is successful, Energy is reduced by 1
#
#    P - Plant a crop
#      - Option will only appear if on an empty space
#      - Shows error message if there are no seeds in the bag
#      - If successful, Energy is reduced by 1
#
#    H - Harvests a crop
#      - Option will only appear if crop can be harvested, i.e., turns
#        left to grow is 0
#      - Option shows the money gained after harvesting
#      - If successful, Energy is reduced by 1
#
#    R - Return to town
#      - Does not cost energy
#----------------------------------------------------------------------
def in_farm(game_vars, farm, seeds, seed_list, position_index):
    #To replace the posittion that the player was in when they move to blank.
    def replace(position_index):
        for n in farm:
            for position in n:
                for each in position:
                        if each == ' X ':
                            farm[position_index[0]][position_index[1]][1] = '   '


    def move(user_input, position_index, farm):
        if user_input.upper() == 'W':
            if position_index[0] == 0:
                print('Sorry, You are not allowed to move up.')
                

            else:
                replace(position_index)
                farm[position_index[0] - 1][position_index[1]][1] = ' X '
                return True

        elif user_input.upper() == 'S':
            if position_index[0] == 4:
                print('Sorry, You are not allowed to move down.')
                

            else:
                replace(position_index)
                farm[position_index[0] + 1][position_index[1]][1] = ' X '
                return True

        
        elif user_input.upper() == 'A':
            if position_index[1] == 0:
                print('Sorry you are not allowed to move left.')
            

            else:
                replace(position_index)
                farm[position_index[0]][position_index[1] - 1][1] = ' X '
                return True

        else:
            if position_index[1] == 4:
                print('Sorry you are not allowed to move right.')
            

            else:
                replace(position_index)
                farm[position_index[0]][position_index[1] + 1][1] = ' X '
                return True

    def plant(game_vars, farm, position_index, seed_opt, seeds):
        #1st step - make the first space in the list into the Crop name
        #2nd step - make the third space in the list into the growth.
        #3rd step - Minus 1 from the total amount of seeds from the crop that the user planted.
        farm[position_index[0]][position_index[1]][0] = list(game_vars['bag'].keys())[seed_opt - 1]
        farm[position_index[0]][position_index[1]][2] = f' {seeds[list(game_vars['bag'].keys())[seed_opt - 1]].get('growth_time')} '
        game_vars['bag'][(list(game_vars['bag'].keys())[seed_opt - 1])] -= 1

    def harvest(game_vars, farm, position_index, seeds):
        #1st line - Increase the total amount of money once they harvest.
        #4th line - Replace the crop name to a blank space
        #5th line - Replace the growth time to a blank space.
        game_vars['money'] += seeds[farm[position_index[0]][position_index[1]][0]].get('crop_price')
        print(f'You have harvest {seeds[farm[position_index[0]][position_index[1]][0]].get('name')} and sold it for ${seeds[farm[position_index[0]][position_index[1]][0]].get('crop_price')}!')
        print(f'You now have ${game_vars['money']}!')
        farm[position_index[0]][position_index[1]][0] = '   '
        farm[position_index[0]][position_index[1]][2] = '   '

    while True:
        draw_farm(farm)
        #Finding the position index of player.
        for n in farm:
            for position in n:
                for each in position:
                        if each ==  ' X ':
                            position_index = [farm.index(n), n.index(position)]
        print(f'Energy: {game_vars['energy']}')
        print('WASD [Move]')
        if farm[position_index[0]][position_index[1]][0] == '   ':
            print('P)lant')

        elif farm[position_index[0]][position_index[1]][2] == ' 0 ':
            print(f'H)arvest {seeds[farm[position_index[0]][position_index[1]][0]].get('name')} for ${seeds[farm[position_index[0]][position_index[1]][0]].get('crop_price')}')
        print('R)eturn')
        user_input = input('Your choice? ')

        if user_input.upper() == 'R':
            print('Returning to Town....')
            break

        elif game_vars['energy'] == 0:
            print('You\'re too tired. You should get back to town.')
            

        elif user_input.upper() == 'P':
            #Check if the first varaible in the list if its a blank space
            if farm[position_index[0]][position_index[1]][0] == 'HSE' or  farm[position_index[0]][position_index[1]][0] != '   ':
                    #Check if there is no more seeds left in the bag
                    if game_vars['bag'].get('LET') == 0 or game_vars['bag'].get('POT') == 0 or game_vars['bag'].get('CAU') == 0:
                        print('You do not have any seeds left!')
                    print('You cannot plant here!')

            else:
                print('What do you wish to plant?')
                print('-' * 65)
                print(f'     {'Seed':20} {'Days to Grow':15} {'Crop Price':15} {'Available'}')
                print('-' * 65)
                #Printing the list of crops that the user bought from the shop.
                n = 1
                for each in game_vars['bag']:
                    print(f'{n})   {seeds[each].get('name'):<25} {seeds[each].get('growth_time'):<15} {seeds[each].get('crop_price'):<15} {game_vars["bag"].get(each):<13}')
                    n += 1
                seed_opt = int(input('Your choice?'))
                #Checks if the user has input the wrong value
                if seed_opt < 0 or seed_opt > len(seed_list):
                        print('Please put in the correct value.')

                else:
                    #Checks if the crop that the user wants to plant has enough seeds.
                    if game_vars['bag'].get(list(game_vars['bag'].keys())[seed_opt - 1]) == 0:
                        print(f'There is no more seed left for {seeds[list(game_vars['bag'].keys())[seed_opt - 1]].get('name')}.')

                    else:
                        plant(game_vars, farm, position_index, seed_opt, seeds)
                        game_vars['energy'] -= 1
            
        elif user_input.upper() == "H":
            #Checks if there is any crop grown at that position where the player is at.
            if farm[position_index[0]][position_index[1]][2] == '   ':
                print('There is nothing to harvest here!')
            #Checks if the growth time has reached 0
            elif farm[position_index[0]][position_index[1]][2] != ' 0 ':
                print(f'{seeds[farm[position_index[0]][position_index[1]][0]].get('name')} is not ready for harvest yet!')

            else:
                harvest(game_vars, farm, position_index, seeds)
                game_vars['energy'] -= 1

        else:
            #Checks if the user has hit the wall.
            if move(user_input, position_index, farm) == True:
                game_vars['energy'] -= 1

#----------------------------------------------------------------------
# show_stats(game_vars)
#
#    Displays the following statistics:
#      - Day
#      - Energy
#      - Money
#      - Contents of Seed Bag
#----------------------------------------------------------------------
def show_stats(game_vars):
    print(f'+{'-' * 50}+')
    print(f"{'|':3}Day {game_vars['day']:<7}   Energy: {game_vars['energy']:<7}    Money: ${game_vars['money']:<7}|")
    #This will be printed if the user did not buy anything from the shop or there is no more seeds left in the bag.
    if game_vars['bag'] == {} or (game_vars['bag'].get('LET') == 0 and game_vars['bag'].get('POT') == 0 and game_vars['bag'].get('CAU') == 0):
        print(f'{'|':2} You have no seeds. {'|':>30}')

    else:
        print(f'{'|':2} Your seeds: {'|':>37}')
        for each in game_vars['bag']:
            print(f'{'|':4} {seeds[each].get('name'):<11}{':':<11}{game_vars['bag'].get(each):<24}|')
    print(f'+{'-' * 50}+')

#----------------------------------------------------------------------
# end_day(game_vars)
#
#    Ends the day
#      - The day number increases by 1
#      - Energy is reset to 10
#      - Every planted crop has their growth time reduced by 1, to a
#        minimum of 0
#----------------------------------------------------------------------
def end_day(game_vars, farm):
    game_vars['day'] += 1
    game_vars['energy'] = 10
    #Minus 1 day off from each crop that has been planted.
    for n in farm:
            for position in n:
                for each in position:
                        if each ==  'CAU' or each == 'LET' or each =='POT':
                            if farm[farm.index(n)][n.index(position)][2] != ' 0 ':
                                days = int(farm[farm.index(n)][n.index(position)][2].strip(' ')) - 1
                                farm[farm.index(n)][n.index(position)][2] = f' {days} '
#----------------------------------------------------------------------
# save_game(game_vars, farm)
#
#    Saves the game into the file "savegame.txt"
#----------------------------------------------------------------------
def save_game(game_vars, farm):
    with open('savegame.txt', 'w') as file:
        game_str = str(game_vars)
        farm_str = str(farm)
        #write to the file
        file.write(game_str + '\n')
        file.write(farm_str + '\n')


#----------------------------------------------------------------------
# load_game(game_vars, farm)
#
#    Loads the saved game by reading the file "savegame.txt"
#----------------------------------------------------------------------
def load_game(game_vars, farm):
    with open('savegame.txt', 'r') as file:
        #read lines from the file
        lines = file.readlines()
        #Checking if there is any saved game.
        if lines == []:
            return False
        else:
        #convert string back to their original types
            loaded_dict = eval(lines[0].strip())
            loaded_farm = eval(lines[1].strip())      
            return loaded_dict, loaded_farm
#----------------------------------------------------------------------
#    Main Game Loop
#----------------------------------------------------------------------

print("----------------------------------------------------------")
print("Welcome to Sundrop Farm!")
print()
print("You took out a loan to buy a small farm in Albatross Town.")
print("You have 30 days to pay off your debt of $100.")
print("You might even be able to make a little profit.")
print("How successful will you be?")
print("----------------------------------------------------------")

# Write your main game loop here
print('1) Start a new game')
print('2) Load your saved game')
print('3) Show leaderboard')
print()
print('0) Exit Game')
user_input = int(input('Your choice? '))
if user_input == 0:
    print('Bye Bye! See you again')

elif user_input == 3:
    file = open('highscoreboard.txt', 'r')
    lines = file.readlines()
    if lines == []:
        print('There is nothing here....')

    else:
        #Printing of scores from descending order
        sorted_scores = []
        every_scores = []
        for i in lines:
            each = i.strip().split(',')
            sorted_scores.append(int(each[1]))
            every_scores.append(each)
        #Ranging every score from descending order.
        sorted_scores.sort(reverse= True)
        n = 1
        print(f'{'Name':<30} {'Scores'}')
        print('-'*40)
        for each in sorted_scores:
            for i in every_scores:
                if each == int(i[1]):
                    print(f'{n}) {i[0]:<28} {each}')
                    #This is to avoid the duplicates of names if some of them have the same score
                    every_scores.remove(i)
                    break
            #Printing the top 5 only.
            n += 1
            if n == 6:
                break
            
else:
    if user_input == 2:
        #Checks if there is any game saved.
        if load_game(game_vars, farm) ==  False:
            print("There is no saved game.")
            print('Redirecting you to a new game :)')
        else:   
            game_vars, farm = load_game(game_vars, farm)
    while True:
        show_stats(game_vars)
        in_town()
        user_choice = int(input('Your choice?'))
        if user_choice == 0:
            print('Bye bye! See you again!')
            break

        elif user_choice == 1:
            in_shop(game_vars, seeds)

        elif user_choice == 2:
            in_farm(game_vars, farm, seeds, seed_list, position_index)
             # Returning the position of player back to the position of house after they leave their farm.
            for n in farm:
                for position in n:
                    for each in position:
                            if each == ' X ':
                                farm[farm.index(n)][n.index(position)][1] = '   '
                                farm[2][2][1] = ' X '

            
        elif user_choice == 3:
            print('Ending day...')
            print('ZZZzzzzzzzzz')
            end_day(game_vars, farm)
            #Checks if the number of days have past 20.
            if game_vars['day'] == 21:
                print(f'You have ${game_vars['money']} after 20 days.')
                if game_vars['money'] >= 100:
                    print(f'You paid off your debt of $100 and made a profit of ${game_vars['money'] - 100}.')
                    print('You win!')
                    #Adding the user into the leaderboard
                    file = open('highscoreboard.txt', 'a')
                    user_name = input('Please enter your name so that it will be stored in the leaderboard: ')
                    file.write(f'{user_name},{game_vars['money'] - 100}\n')
                    file.close()

                else:
                    print('You lose. You did not manage to pay off your debt. :(')
                print('Game Over.')
                break
        
        elif user_choice == 9:
            print('Your game has been saved.')
            save_game(game_vars, farm)
        else:
            print('Hey! Put in a valid number!')
