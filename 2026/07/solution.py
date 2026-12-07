data = open("input.txt", "r").read().strip().split("\n")

# types:
# - fixed    => at 10606,13707
# - relative => +17,-161 from A
# - between  => between F and C

points = {}

for line in data:
    words = line.split(" ")
    
    name = words[0]
    
    if "between" in line:
        points[name] = (
            name,
            words[-1],
            words[-3],
            "between"
        )
        
    elif "at" in line:
        points[name] = (
            name,
            *[int(x) for x in words[-1].split(",")],
            "at"
        )
        
    elif "from" in line:
        points[name] = (
            name,
            *[int(x) for x in words[2].split(",")],
            words[-1], 
            "from"
        )

def get_location(pointName):
    point = points[pointName]
    
    pointType = point[-1]
    
    if pointType == "at":
        return (point[1], point[2])
    elif pointType == "from":
        x,y = get_location(point[3])
        return (x + point[1], y + point[2])
    elif pointType == "between":
        xa, ya = get_location(point[1])
        xb, yb = get_location(point[2])
        x = (xa + xb) // 2
        y = (ya + yb) // 2
        
        return (x, y)

def part1():
    return get_location("SHOVEL")


if __name__ == "__main__":
    print("Solution part 1:", part1())