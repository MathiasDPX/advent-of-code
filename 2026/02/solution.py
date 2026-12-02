data = open("input.txt", "r").read()
waypoints = list(data.strip())

ORDER = "roygbv"
idx = {}
    
for i, letter in enumerate(list(ORDER)):
    idx[letter] = i


def dist(a, b):
    # Distance from waypoint A to waypoint B
    
    if a == b:
        # Same to same is one round trip (so 6, the length of ORDER)
        return 6
    
    # Calculate the distance between A and B, may be negative
    c = idx[b] - idx[a]
    if c < 0:
        # Destination is behind origin, do a round-trip less the distance
        return 6 + c
    else:
        return c

def part1(program=waypoints):        
    pos = "r"
    result = 0
    
    for waypoint in program:
        result += dist(pos, waypoint)
        pos = waypoint
        
    return result

def part2(program=waypoints):
    wp_types = list(ORDER)
    
    freq = {}
    for wp_type in wp_types:
        freq[wp_type] = program.count(wp_type)
        
    def max_dist(origin, possibilities):
        # Calculate the furthest waypoint from origin
        max_dest = None
        max_dest_dist = -1
        
        for possibility in possibilities:
            if max_dest is None:
                max_dest = possibility
                max_dest_dist = dist(origin, max_dest)
            else:
                d = dist(origin, possibility)
                if max_dest_dist < d:
                    max_dest_dist = d
                    max_dest = possibility
        
        return max_dest
    
    newprogram = []
    pos = "r"
    
    while len(wp_types) != 0:
        next = max_dist(pos, wp_types)
        newprogram.extend([next] * freq[next])
        pos = next
        wp_types.remove(next)
        
        
    return part1(newprogram)

if __name__ == "__main__":
    print("Part 1 solution:", part1())
    print("Part 2 solution:", part2())