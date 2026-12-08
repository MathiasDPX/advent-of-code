from math import ceil, sqrt

data = open("input.txt", "r").read().strip().split("\n")

SEED, PWD_START, PWD_LENGTH = [line.split(":")[1].strip() for line in data]
PWD_START, PWD_LENGTH = int(PWD_START), int(PWD_LENGTH)


def part1():
    password = SEED
    step = 1
    
    while len(password) < PWD_LENGTH + PWD_START:
        # find the N letters that start from the Nth letter in the string
        copy = password[step-1:step*2-1]
        
        password += copy[::-1]
        
        step += 1
        
    return password[PWD_START-1:PWD_START+PWD_LENGTH-1]

def _letter(p):
    # get letter at idx p
    
    while p > len(SEED):
        d = p - len(SEED)
        
        # N is the step that added the letter
        N = ceil( (-1 + sqrt(1 + 8*d)) / 2)
        
        k = d - N*(N-1) / 2
        p = 2*N - k
        
    return SEED[int(p)-1]

def part2():
    password = ""
    for i in range(PWD_LENGTH):
        password += _letter(PWD_START + 10**14 + i)
        
    return password

if __name__ == "__main__":
    print("Solution part 1:", part1())
    print("Solution part 2:", part2())