file = open("day4.txt")
barcodes = [line.strip() for line in file]

result = 0
for barcode in barcodes:
    for k in range(1, len(barcode) + 1):
        instructions = {}
        works = True
        for i in range(len(barcode)):
            color = barcode[i]
            if color == "?":
                continue
            if instructions.get(i % k, color) != color:
                works = False
                break
            instructions[i % k] = color
        if works:
            result += k
            break
print(f"Part 1: {result}")

barcode = "".join(barcodes)
for k in range(1, len(barcode) + 1):
    instructions = {}
    works = True
    for i in range(len(barcode)):
        color = barcode[i]
        if color == "?":
            continue
        if instructions.get(i % k, color) != color:
            works = False
            break
        instructions[i % k] = color
    if works:
        result = k
        break
print(f"Part 2: {result}")
