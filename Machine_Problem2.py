import os
import keyboard
import time
import random
import gamedata

points = 0

"""Print map"""
def printmap(grid):
    os.system("cls")
    for row in grid:
        print(" ".join(row))

"""Swaps the position with the current icon and the position of its movement"""
def moveicon(grid, new_x, new_y, current_x, current_y, icon, current_icon):
    grid[current_y][current_x] = current_icon
    grid[new_y][new_x] = icon
    return grid

#starting display and will ask the user which mode does he want to play: Randomized or preset
def display():
    print("=*=*=*=*=*=*=*=*=*=*=* Welcome to DeRIVE *=*=*=*=*=*=*=*=*=*=*=")
    print("       Every move counts. Every turn decides your fate.")
    print("""\nGoal:
    Navigate the maze and reach the exit to advance to the next level!""")
    print("""\nInstructions:
    W - Floor it! Move forward
    A - Turn the wheel left
    S - Hit the brakes and shift down!
    D - Turn the wheel right
    Enter - Pick up the number below your tires
    X - Pit stop! Exit the run""")

    print("""\nSelect Your Track:
    Preset Maze - Prebuilt courses from easy to hard
    Randomized Maze - Every run is a new drive, full of surprises!""")

    while True:
        user_input = input("\nGear up! Choose mode (p = preset / r = random): ").lower()
        if user_input == "p":
            return "preset"
        elif user_input == "r":
            return "randomized"
    
#play the level
def play_maze(level, mode):
    #initialize everything needed for the puzzle
    global points
    starting_grid = []
    level_title = ""
    #get the answer and question from random_equations
    question, answer = gamedata.get_random_equations()
    collected_numbers = []
    numberlist = ["1","2","3","4","5","6","7","8","9","0","1","2","3","4","5","6","7","8","9","0"]
    grid = list([])
    curr_x = 0
    curr_y = 0
    car_icon = ">"
    current_icon = "*"
    previous_icon = "*"
    finish_y = 0
    finish_x = 0
    new_x = 0
    new_y = 0

    if mode == "preset":
        level_title = str(level).upper()
        starting_grid, finish_y, finish_x = gamedata.mazes(level)
            #randomized starting position of car
        while True:
            curr_x = random.randint(1, len(starting_grid[0]) - 1)
            curr_y = random.randint(0, len(starting_grid) - 1)
            new_x = curr_x
            new_y = curr_y
            if starting_grid[new_y][new_x] == "*":
                break
                #find exit
        
    if mode == "randomized":
        level_title = str(level).upper()
        starting_grid = gamedata.prims_maze()
        curr_x = gamedata.x
        curr_y = gamedata.y
        new_x = curr_x
        new_y = curr_y
        #scatter the numberlist
        for numbers in numberlist:
            while True:
                random_x = random.randint(1, len(starting_grid[0]) - 1)
                random_y = random.randint(1, len(starting_grid) - 1)
                if starting_grid[random_y][random_x] == "*":
                    starting_grid[random_y][random_x] = numbers
                    break
        finish_y = gamedata.endpoint_x
        finish_x = gamedata.endpoint_y
    #.copy() is important to not alter the starting_grid with the grid changes during driving the car
    grid = moveicon(starting_grid.copy(), new_x, new_y, curr_x, curr_y, car_icon, current_icon)
    
    printmap(grid)
    print(f"\n================{level_title}================")
    print(f"\nRoad test: {question}")
    print(f"Drive Code: {"".join(collected_numbers)}")
    print(f"Turbo Points: {points}")
    
    """
    GAME START
    It waits for a key and if its a valid key it will move
    """
    
    while True:
        key = keyboard.read_key()
        match key:
            case "w":
                new_y = new_y - 1
                car_icon = "^"
            case "a":
                new_x = new_x - 1
                car_icon = "<"
            case "s":
                new_y = new_y+1
                car_icon = "v"
            case "d":
                new_x = new_x+1
                car_icon = ">"
            case "enter":
                time.sleep(0.3)
                if current_icon != "*":
                    collected_numbers.append(current_icon)
                    current_icon = "*"
            case "x":
                break
            case "c":
                time.sleep(0.3)
                return True 
            case _:
                continue
            
        """Iif car hit a wall, revert the previous coordinates and continue"""
        if (new_x == curr_x and new_y == curr_y) or (starting_grid[new_y][new_x] == "|"):
            new_x, new_y = curr_x, curr_y
            continue
        
        """If the position it moved into is a number make make it the previous_icon"""
        if starting_grid[new_y][new_x] != "*":
            previous_icon = starting_grid[new_y][new_x]
        else:
            previous_icon = "*"

        """Update and reprint the grid, print collected numbers, and update current coordinates and current icon"""
        grid = moveicon(grid, new_x, new_y, curr_x, curr_y, car_icon, current_icon)
        printmap(grid)
        print(f"\n================{level_title}================")
        print(f"\nRoad Test: {question}")
        print(f"Drive Code: {"".join(collected_numbers)}")
        print(f"Turbo Points: {points}")
        curr_x, curr_y = new_x, new_y
        current_icon = previous_icon
        
        """FINISH LINE"""
        if (curr_x == finish_x and curr_y == finish_y):
            if "".join(collected_numbers) == answer:
                print("You nailed the route!")
                print("Shifting gears... next level ahead!")
                time.sleep(2)
                return True
            else:
                print(f"Mission failed! The answer is {answer}.")
                print("Engine sputtered... take another lap.")
                time.sleep(2)
                return False
        time.sleep(0.3)
    pass

#main function
def main():
    next = ""
    global points
    mode = display()
    if mode == "preset":
        levels = ["level_1","level_2","level_3","level_4","level_5","level_6","level_7","level_8","level_9","level_10"]
        for current_level in levels: 
            if play_maze(current_level, mode):
                points +=1
            else:
                print("You steered through it... kudos, driver!")
                break
            os.system("cls")
            time.sleep(0.5)
            print("======================MAIN MENU======================")
            next = input("Continue? (y to continue): ").lower()
            if next == "y":
                print("OK NEXT LEVEL......")
                time.sleep(2)
            else:
                break
        if points == 10:
            os.system("cls")
            print("=========CONGRATSS YOU WIN LIKE A TRUE DeRIVER=========")
            print("PROGRAMMERS: ")
            print("Abuana, Marianne Bless")
            time.sleep(1)
            print("Albolote, Royce ")
            time.sleep(1)
            print("Amistoso, Julio Cesar")
            time.sleep(1)
            print("Judiadan, Ronzel Gutierrez")
            time.sleep(1)
            print("Panoy, Josh Abraham")
            time.sleep(10)
    if mode == "randomized":
        while True:
            if not (play_maze("Randomized Level", mode)):
                break           
            points += 1
            time.sleep(0.5)
            os.system("cls")
            print("======================MAIN MENU======================")
            next = input("Continue? (y to continue): ").lower()
            if next == "y":
                print("OK NEXT LEVEL......")
                time.sleep(2)
            else:
                break
            
if __name__ == "__main__":
    main()

