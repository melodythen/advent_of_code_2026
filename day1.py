from pathlib import Path

#GOAL: Calculate the product of the top 3 most common and bottom 3 least common numbers from the input file


input_file = Path("inputs/day1.txt")
counts : dict[int, int] = {}
with input_file.open() as f:
    for x in f.read().splitlines():
        num = int(x)
        counts[num] = counts.get(num, 0) + 1

if len(counts) < 3:
    raise ValueError("Not enough unique numbers to calculate top and bottom 3.")

top_3 :list[tuple[int, int]]= []
bottom_3: list[tuple[int, int]] = []

for key, value in counts.items():
    top_3.append((key, value))
    top_3.sort(key=lambda x: x[1], reverse=True)
    top_3 = top_3[:3]

    bottom_3.append((key, value))
    bottom_3.sort(key=lambda x: x[1])
    bottom_3 = bottom_3[:3]

most_common_multiplcated_total = top_3[0][0] * top_3[1][0] * top_3[2][0]
least_common_multiplcated_total = bottom_3[0][0] * bottom_3[1][0] * bottom_3[2][0]

print(f"Most common multiplcated_total: {most_common_multiplcated_total}")
print(f"Least common multiplcated_total: {least_common_multiplcated_total}")
    