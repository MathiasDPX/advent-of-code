data = open("input.txt", "r").read().strip()

# Create a map with true or false if the square contains a tree (#)
map = [[char == "#" for char in line.strip()] for line in data.split("\n")]

width, height = len(map[0]), len(map)


def part1():
    squares = 0

    for y, line in enumerate(map[:-1]):
        for x in range(len(line) - 2):
            for i in range(x+1, len(line)):
                topleft = map[y][x]
                topright = map[y][i]
                
                if not topleft or not topright:
                    # No tree in top left or top right corner
                    continue
                
                spacing = i - x
                nx, ny = x + spacing, y + spacing
                
                if nx >= width or ny >= height:
                    continue
                    
                bottomleft = map[ny][x]
                bottomright = map[ny][nx]
                
                if bottomleft and bottomright:
                    squares += 1
                    #print(f"Square from ({x};{y}) to ({nx};{ny})")
                    
    return squares

def part2():
    trees = {
        (x, y)
        for y in range(height)
        for x in range(width)
        if map[y][x]
    }
    
    squares = set()
    
    for x, y in trees:
        for i, j in trees:
            dx, dy = i - x, j - y
                
            # ignore vector going backwards
            if (j, i) <= (y, x):
                continue
                
            if abs(dy) > abs(dx):
                continue
                
            # vector rotated 90deg clockwise
            cw = (-dy, dx)
            
            # calculate all sides
            ax, ay = x + cw[0], y + cw[1]
            cx, cy = ax + dx, ay + dy
            
            # out of bounds
            if not (0 <= ax < width and 0 <= ay < height):
                continue
            if not (0 <= cx < width and 0 <= cy < height):
                continue
            
            if (ax, ay) in trees and (cx, cy) in trees:
                # calculate the last vector after last check for maximal optimization :nerd:
                bx, by = x + dx, y + dy
                
                # store the square in a set to prevent duplicates
                squares.add(frozenset({
                    (x, y),
                    (ax, ay),
                    (bx, by),
                    (cx, cy)
                }))
                    
    return len(squares)

                
if __name__ == "__main__":
    print("Solution part 1:", part1())
    print("Solution part 2:", part2())