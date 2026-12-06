"""Advent of Code - Day 01 - Dusty Shed.

A lost inventory of container ID numbers. The task is to find the three most
common IDs and multiply them, to guess which IDs label the missing gizmos,
contraptions, and apparatuses.
"""

import copy
from typing import Dict, List, Tuple

from aoc import read_lines

def convert_to_ints(puzzle_input):
    """Parse every line of the raw puzzle input into an int.

    Returns a brand-new list, so the caller's input is never mutated.
    """
    return [int(x) for x in puzzle_input]

def tally_nums(input_as_ints: int) -> Dict[int,int]:
    """Count how many times each distinct value occurs.

    Returns a dict mapping each value to its frequency. Seeding the keys
    with `dict.fromkeys(..., 0)` gives every value a count of 0 to start
    from, which the loop then increments once per occurrence.
    """
    tally_nums = dict.fromkeys(input_as_ints, 0)
    for i in input_as_ints:
        tally_nums[i]+=1
    return tally_nums

def sort_by_counts(count: Dict[int,int]) -> List[Tuple[int,int]]:
    """Order (value, count) pairs from most to least frequent.

    `sorted` compares the whole pair by default, so `key` explicitly
    selects the count (index 1) as the comparison key, and `reverse=True`
    places the largest counts first.
    """
    return sorted(count.items(),key= lambda item:item[1], reverse=True)
    
def part1(puzzle_input):
    """Product of the three most frequently occurring values.

    Parses the input, tallies it, sorts by count descending, then takes
    the values from the first three entries and multiplies them.
    """
    inputs_as_ints = convert_to_ints(puzzle_input)
    counts=tally_nums(inputs_as_ints)
    sorted_counts=sort_by_counts(counts)
    return sorted_counts[0][0]*sorted_counts[1][0]*sorted_counts[2][0]
    
def part2(puzzle_input):
    """Product of the three least frequently occurring values.

    Same parse/tally/sort as part1, but grabs the three entries at the
    end of the count-sorted list (the lowest counts) and multiplies them.
    """
    inputs_as_ints = convert_to_ints(puzzle_input)
    counts=tally_nums(inputs_as_ints)
    sorted_counts=sort_by_counts(counts)
    return sorted_counts[-1][0]*sorted_counts[-2][0]*sorted_counts[-3][0]


if __name__ == "__main__":
    # Guard so the code only runs when this file is executed directly,
    # not when it is imported as a module.
    puzzle_input = read_lines("Day01-input.txt")
    # Each part gets its own deep copy so neither call can disturb the
    # other, and an unsolved part is reported instead of crashing.
    try:
        print("Part 1:", part1(copy.deepcopy(puzzle_input)))
    except NotImplementedError:
        print("Part 1: not solved yet")
    try:
        print("Part 2:", part2(copy.deepcopy(puzzle_input)))
    except NotImplementedError:
        print("Part 2: not solved yet")
