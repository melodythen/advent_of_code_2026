#given that the waypoint is like roygbvroygbvroygbv... infintely
# you have an input (program) that is a mix of the letters r o y g b v.
# Goal: going through the input, see how much the total distance is. 
# ex: if the input is obbvb, it will start from r, move 1 distance to the o, then move 3 to the b 
#  then move 6 to the next b then 1 to the v then move 5 to the next b, total distance 16)

# my approach: loop through roygbv ; and for each letter in the input, calculate the distance from the current position to the target letter, then update the current position and add the distance to the total.

from pathlib import Path
waypoint = "roygbv"
input_file = Path("inputs/day2.txt")
with open(input_file) as f:
    input_program = f.read().strip()

current_position = 0
total_distance = 0


for letter in input_program:
    target_position = waypoint.index(letter)
    if target_position < current_position: #( b -> r )
        target_position += len(waypoint) 
        total_distance += target_position - current_position
    elif target_position == current_position: #(r -> r)
        total_distance += len(waypoint)
    else: #( r -> o)
        total_distance += target_position - current_position
    current_position = waypoint.index(letter)

print(f"Total distance: {total_distance}")



#longest possible distance given input

counts = dict.fromkeys(waypoint, 0)
for letter in input_program:
    counts[letter] += 1

longest_distance = 0
current_position = 0
for letter in "rvbgyo": # iterate in the order of the longest distance calculation
    count = counts[letter]
    if count == 0:
        continue
    #first travel to the character if needed
    target_position = waypoint.index(letter)
    if target_position < current_position: 
        target_position += len(waypoint) 
        longest_distance += target_position - current_position
    elif target_position == current_position: 
        longest_distance += len(waypoint)
    else: 
        longest_distance += target_position - current_position
    current_position = waypoint.index(letter)
    longest_distance += (count - 1) * len(waypoint)

print(f"Longest possible distance: {longest_distance}")




### modulo way 

#1 

position = 0
total_distance = 0

for letter in input_program:
    target = waypoint.index(letter)
    distance = target - position
    if distance <= 0:
        distance += len(waypoint)

    total_distance += distance
    position = target

print(f"Total distance: {total_distance}")

#2

counts = dict.fromkeys(waypoint, 0)
for letter in input_program:
    counts[letter] += 1

position = 0
total_distance = 0

for letter in "rvbgyo":
    count = counts[letter]
    if count == 0:
        continue

    target = waypoint.index(letter)
    distance = target - position
    if distance <= 0:
        distance += len(waypoint)

    total_distance += distance + (count - 1) * len(waypoint)
    position = target

print(f"Longest possible distance: {total_distance}")