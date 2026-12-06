"""Advent of Code - Day 02 - Fulminating Farmland.

A farm robot follows a repeating six-colour waypoint ring (roygbv) starting
at red. Its program is one colour per step, naming the colour of the next
waypoint to head for; each move's distance is how far forward the robot
travels to reach the next waypoint of that colour.
"""

import copy

from aoc import read_lines

# Module-level read of the puzzle input: a list with one string per line.
puzzle_input = read_lines("Day02-input.txt")

def sort_input(input:str) -> str:
    """Group the characters into the order "rvbgyo".

    Grouping equal letters together is what maximises the distance: a single
    move can be at most a full lap (6), and that is exactly what the robot
    travels each time it repeats the same colour. The order then handles the
    jumps between different colours: "rvbgyo" walks the ring "roygbv"
    backwards, so each jump from one colour group to the next is the longest 
    possible step between remaining colours.
    """
    #Sort the input r,v,b,g,y,o
    output = ""
    for letter in "rvbgyo":
        letter_count = input.count(letter)
        output += (letter*letter_count)
    return output

def getMoveDist(current:str, next:str) -> int: 
    """Forward distance from one colour to the next on the "roygbv" ring.

    Wraps forward (+6) when the destination sits behind the source; an
    unchanged colour returns 6, a full lap.
    """
    
    pattern = "roygbv"
    current_index = pattern.index(current)
    next_index = pattern.index(next)
    if current_index == next_index:
        return 6
    if (next_index < current_index):
        next_index+=6
    return next_index-current_index
    

def part1_inner(input_line):
    """Total forward distance to walk ``input_line`` starting from "r"."""
    current = "r"
    moves = 0
    for character in input_line:
        moves+=getMoveDist(current,character)
        current=character
    return moves

def part1(inputLine):
    """Distance for the line in its original order."""
    # The input is a list of lines; this puzzle's data is all on line 0.
    return part1_inner(inputLine[0])


def part2(puzzle_input):
    """Maximum distance over all rearrangements of the line's letters.

    The maximising order is built by `sort_input`.
    """
    # Re-order the characters before walking them, then reuse part1_inner.
    sorted = sort_input(puzzle_input[0])
    return part1_inner(sorted)


if __name__ == "__main__":
    # Only runs when executed directly. Each part gets its own deep copy so
    # neither disturbs the other; unsolved parts are reported, not crashed.
    try:
        print("Part 1:", part1(copy.deepcopy(puzzle_input)))
    except NotImplementedError:
        print("Part 1: not solved yet")
    try:
        print("Part 2:", part2(copy.deepcopy(puzzle_input)))
    except NotImplementedError:
        print("Part 2: not solved yet")
