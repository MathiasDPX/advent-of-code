from collections import deque
from itertools import combinations

data = open("input.txt").read().strip()

raw_regions = data.split("\n\n")
regions = []

def bfs_maze_solver(maze, start, goal):
    start = (start[1], start[0])
    goal = (goal[1], goal[0])
    
    rows, cols = len(maze), len(maze[0])
    visited = [[False for _ in range(cols)] for _ in range(rows)]
    queue = deque([(start, [start])])  # queue holds (cell, path_so_far)

    def in_bounds(x, y):
        return 0 <= x < rows and 0 <= y < cols

    while queue:
        (x, y), path = queue.popleft()

        if not in_bounds(x, y) or maze[x][y] == 1 or visited[x][y]:
            continue

        visited[x][y] = True

        if (x, y) == goal:
            return path

        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy
            if in_bounds(nx, ny) and not visited[nx][ny] and maze[nx][ny] == 0:
                queue.append(((nx, ny), path + [(nx, ny)]))

    return None


shelters = []
robots = []
regions = []

class Region:
    def __init__(self, raw_map):
        self.robots = []
        self.shelters = []
        self._raw_map = raw_map        
        
        self.map = []
        for y, line in enumerate(region.split("\n")):
            line_list = []
            for x, char in enumerate(list(line)):
                if char == "#":
                    line_list.append(True)
                else:
                    line_list.append(False)
        
                if char == "@":
                    self.robots.append((x, y))
                elif char == "S":
                    self.shelters.append((x, y))
        
            self.map.append(line_list)

for region in raw_regions:
    regions.append(Region(region))


def part1():
    result = 1
    
    for region in regions:
        solutions = []
        
        for robot in region.robots:
            for shelter in region.shelters:
                path = bfs_maze_solver(region.map, robot, shelter)

                if path is None:
                    continue
                    
                solutions.append([robot, shelter, len(path) - 1])
                print(f"From {robot} to {shelter} in {len(path) - 1} moves")
    
        shortest_paths = None
        for combination in combinations(solutions, len(region.shelters)):
            robots = [solution[0] for solution in combination]
            shelters = [solution[1] for solution in combination]
            path_length = sum([solution[2] for solution in combination])
            
            if len(shelters) != len(set(shelters)):
                print("nuh")
                continue
            
            if len(robots) != len(set(robots)):
                print("hun")
                continue
            
            if shortest_paths is None:
                shortest_paths = path_length
            elif path_length < shortest_paths:
                shortest_paths = path_length
            
        result *= shortest_paths
        
    return result

                
if __name__ == "__main__":
    print("Solution part 1:", part1())