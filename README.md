DeRIVE – Python Maze Game

DeRIVE is a terminal-based maze game written in Python. The player controls a car inside a maze, collects numbers, solves a math equation, and reaches the exit to advance to the next level.

Objective
Navigate the maze, collect the correct numbers to form the answer to the given equation, and reach the finish point.

Game Modes
Preset Mode

Uses prebuilt mazes

Contains 10 levels with increasing difficulty

Randomized Mode

Generates a new maze every run

Random number placement and exit location

Controls
W - Move up
A - Move left
S - Move down
D - Move right
Enter - Pick up a number
X - Exit the run
C - Skip level

Requirements

Python 3

keyboard module

Install dependency:
pip install keyboard

Files
main.py - Main game logic
gamedata.py - Maze layouts, maze generation, and math equations

How to Run
Run the game using:
python main.py

Note: The game must be run in a terminal or command prompt. Some IDE consoles may not support the keyboard input library.

Winning
In preset mode, the player wins after completing all 10 levels.
In randomized mode, the game continues until the player fails or exits.

Credits
Abuana, Marianne Bless
Albolote, Royce
Amistoso, Julio Cesar
Judiadan, Ronzel Gutierrez
Panoy, Josh Abraham
