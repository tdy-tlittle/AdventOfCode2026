"""
Puzzle:

--- Day 1: Dusty Shed ---
--- Part Two ---
That worked perfectly! The Elves quickly locate all the contraptions, apparatuses, and gizmos they need.

While they're loaded onto the train, you go to help the Elves looking for the remaining three types of
things they need: thingamabobs, thingamajigs, and screws. One of the Elves vaguely recalls her grandfather
complaining about how he had to walk all the way across the shed every time he needed a thingamajig,
thingamabob, or a screw, since there were always so few containers of each.

This time, you'll need to identify the three least common IDs in the list. In the example list above, the
three least common IDs are 45, 78, and 55; these multiply together to produce 193050.

Analyze your list of IDs again. What do you get if you multiply together the three IDs which appear least
often?
"""

# SOLUTION:

from collections import Counter

input_file: str = "day_01_input.txt"
input_file_contents: str = open(input_file).read()

# Initialize a list to store the input values as integers
input_values: list[int] = []

# Read the input data into a list
for line in input_file_contents.splitlines():
    input_values.append(int(line.strip()))

# Get the values that appear least often
least_frequent: list[tuple[int, int]] = Counter(input_values).most_common()[:-4:-1]

# Multiply the three least common values together
answer: int = least_frequent[0][0] * least_frequent[1][0] * least_frequent[2][0]
print(answer)
