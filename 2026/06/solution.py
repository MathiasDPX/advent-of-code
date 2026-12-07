from itertools import combinations

data = open("input.txt", "r").read().strip().split("\n")

connections = {}

for connection in data:
    a, b = connection.split("-")
    
    a = int(a)
    outputs = [int(x) for x in b.split(",")]
    
    if a in connections:
        connections[a].update(outputs)
    else:
        connections[a] = set(outputs)
    
    for output in outputs:
        if output in connections:
            connections[output].add(a)
        else:
            connections[output] = {a}


def part1():
    # peal the graph like an onion :p
    def clean(conns):
        new_connections = {}
        
        # remove light with less than 4 neighbors
        for id, connection in conns.items():
            if len(connection) == 4:
                new_connections[id] = set(connection)
                
        # remove inexistant lights from connection with 4 neighbors
        for id, connection in new_connections.items():
            for light in list(connection):
                if light not in new_connections:
                    connection.remove(light)
                
        return new_connections
    
    conns = connections
    while len(conns) != 1:
        conns = clean(conns)
        
    return list(conns.keys())[0]


def part2():
    # find a corner (2 neighbor)
    corner = None
    for id, conns in connections.items():
        if len(conns) == 2:
            corner = id
            break
        
    u, v = connections[corner]
    pos = {}
    pos[corner] = (0, 0)
    
    # place both edge
    def walk(depart, horizontal):
        last, current, k = corner, depart, 1
        while current is not None:
            pos[current] = (k, 0) if horizontal else (0, k)
            if len(connections[current]) == 2:   # coin d'en face : on s'arrête
                break
            suivant = None
            for n in connections[current]:
                if n != last and len(connections[n]) <= 3:
                    suivant = n
                    break
            last, current, k = current, suivant, k + 1
    
    walk(u, True)
    walk(v, False)
            
    neighbors = {n: set(v) for n, v in connections.items()}
    
    # fill in the interior by propagation
    # repeat until everything is placed
    progress = True
    while len(pos) < len(neighbors) and progress:
        progress = False
        for D in neighbors:
            if D in pos:
                continue
            
            placed = [n for n in neighbors[D] if n in pos]
            
            for B, C in combinations(placed, 2):
                # A is a common neighbor of B and C and different from D
                commons = (neighbors[B] & neighbors[C]) - {D}
                commons = [a for a in commons if a in pos]
                if not commons:
                    continue # B and C are opposite
                
                A = commons[0]
                pos[D] = (
                    pos[B][0] + pos[C][0] - pos[A][0],
                    pos[B][1] + pos[C][1] - pos[A][1],
                )
                progress = True
                break
       
    # find the correct orientation
    orientations = [(swap, sx, sy)
                for swap in (False, True)
                for sx in (1, -1)
                for sy in (1, -1)]
    
    def orienter(v, swap, sx, sy):
        x, y = v
        if swap:
            x, y = y, x
          
        return (x * sx, y * sy)
    
    d12 = (pos[2][0] - pos[1][0], pos[2][1] - pos[1][1])
    d13 = (pos[3][0] - pos[1][0], pos[3][1] - pos[1][1])
    
    for o in orientations:
        if orienter(d12, *o) == (-18, 29) and orienter(d13, *o) == (9, 5):
            correct = o
            
            
    d = (pos[2026][0] - pos[1][0], pos[2026][1] - pos[1][1])
    dx, dy = orienter(d, *correct)
    
    
    # Light 1 is at (47, 30) in the real grid, so add the 
    # displacement
    return (47 + dx, 30 + dy)

    
if __name__ == "__main__":
    print("Solution part 1:", part1())
    print("Solution part 2:", part2())