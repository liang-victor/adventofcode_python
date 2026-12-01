def load_data(file):
    with open(f'2024/input/{file}.txt') as f:
        data = f.read().splitlines()
        return data

class Tile:
    def __init__(self, value=None, color=None):
        self.value = value
        self.color = color

    def __repr__(self):
        return self.value
    

class Board:
    """Coordinate system
    ---> +x
    |
    V +y

    Enables access to individual values using coordinate system
    """

    def __init__(self, data):
        self.data = []
        for row in data:
            self.data.append([Tile(char) for char in row])

    def print(self):
        for row in self.data:
            for char in row:
                print(char, end='')
            print('\n', end='')    

def print_puzzle(puzzle):
    for row in puzzle:
        print(row)


data = load_data("day_4_example")

"""
build a class to hold the puzzle
 - access positions by coordinate
  - access adjacent coordinates in specified directions
 - scan through characters and find the X values
    - loop through different directions around X values
    - scan for XMAS word, mark coordinates as 
- print to console
    
"""


board = Board(data)
board.print()