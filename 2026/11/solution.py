data = open("input.txt", "r", encoding="utf-8").read().strip()

instructions = data.split("\n")


def part1(acc=2026):
    acc = 2026
    for instruction in instructions:
        ns = {"acc": acc}
        
        # yum yum, exec
        if "if" in instruction:
            exec(instruction + " else acc", globals(), ns)
        else:
            exec(instruction, globals(), ns)
            
        acc = ns["acc"]
        
    return acc


if __name__ == "__main__":
    print("Solution part 1:", part1())