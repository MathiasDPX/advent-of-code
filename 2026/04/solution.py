COLORS = ["r", "o", "y", "g", "b", "v"]
barcodes = open("input.txt", "r").read().strip().split("\n")


def get_instruction(barcode):
    # Get the size of the smallest instruction possible
    
    for p in range(1, len(barcode) + 1):
        # p := instruction size
        
        # colors := list of required colors
        # colors[i%p] means we need this color at char i
        colors = [None] * p
        
        for i, char in enumerate(barcode):            
            if char == "?":
                # no required color for this char
                continue
            
            # obj represents the required color for this char
            obj = colors[i % p]
            
            if obj is None:
                # no color is required so we set the required
                # color to this color
                colors[i % p] = char
            elif obj != char:
                # a color is required but it's not the 
                break
        else:
            return p
                        

def part1():
    size = 0
    for barcode in barcodes:
        size += get_instruction(barcode)
        
    return size

def part2():
    barcode = "".join(barcodes)
    instruction = get_instruction(barcode)
    
    return instruction

if __name__ == "__main__":
    print("Solution part 1:", part1())
    print("Solution part 2:", part2())