# Read and parse input
# str to list[int]
data = open("input.txt", "r").read().strip().split("\n")
ids = [int(line) for line in data]


# Common function for both part
# Return a sorted list of tuples with (id, frequency)
def _count_occurences(ids, reverse=False):
    occurences = {}
    
    for id in ids:
        if id in occurences:
            occurences[id] += 1
        else:
            occurences[id] = 1
    
    # Convert occurences {"apples": 3} to a list of set [("apples", 3)] and sort by the key (reverse or not)
    return sorted(occurences.items(), key=lambda x: x[1], reverse=reverse)
    

def part1():
    items = _count_occurences(ids, reverse=True)
    
    # Multiply the id (key) of the top 3 most common
    return items[0][0] * items[1][0] * items[2][0]


def part2():
    items = _count_occurences(ids, reverse=False)
    
    # Multiply the id (key) of the top 3 least common
    return items[0][0] * items[1][0] * items[2][0]


if __name__ == "__main__":
    solution1 = part1()
    print("Solution part 1:", solution1)

    solution2 = part2()
    print("Solution part 2:", solution2)