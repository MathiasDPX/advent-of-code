from itertools import product
from collections import deque
from math import floor

data = open("input.txt", "r").read().strip()
buttons = data.split("]")
buttons = [button.strip().strip("[") for button in buttons][:-1]


def compute_press(press, n=0):
    sn = str(n)
    
    if press.isdigit():
        n = int(sn + press)
    elif press.startswith("*"):
        n *= int(press[1:])
    elif press.startswith("/"):
        n /= int(press[1:])
        n = floor(n)
    elif press[1:-1] == "->":
        n = int(sn.replace(press[0], press[-1]))
    elif press == "bksp":
        if len(sn) == 1:
            n = 0
        else:
            n = int(sn[:-1])
    elif press == "oct":
        n = int(oct(n)[2:])
    
    return n

def part1():
    results = []
    
    for presses in product(buttons, repeat=3):
        n = 0
        for press in presses:
            n = compute_press(press, n)
            
        if n not in set(results):
            results.append(n)
    
    return sum(results)
    

def part2():
    queue = deque([0])
    visited = set()
    
    while len(queue) != 0:
        n = queue.popleft()
        visited.add(n)
        
        for button in buttons:
            new_n = compute_press(button, n)
            if new_n > 9999:
                continue
            
            if new_n not in visited and new_n not in queue:
                queue.append(new_n)
                
    return sum(visited)
            
    
if __name__ == "__main__":
    print("Solution part 1:", part1())
    print("Solution part 2:", part2())