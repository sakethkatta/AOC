def press(button, value):
    if button.isdigit():
        return int(str(value) + button)
    if button[0] == "*":
        return value * int(button[1:])
    if button[0] == "/":
        return value // int(button[1:])
    if "->" in button:
        a, b = button.split("->")
        return int(str(value).replace(a, b))
    if button == "oct":
        return int(oct(value)[2:])
    if value < 10:
        return 0
    return int(str(value)[:-1])


file = open("day5.txt")
buttons = [button.strip("[]") for button in file.readline().split()]

values = {0}
for step in range(3):
    next_values = set()
    for value in values:
        for button in buttons:
            next_values.add(press(button, value))
    values = next_values

result = sum(values)
print(f"Part 1: {result}")

seen = {0}
stack = [0]
while stack:
    value = stack.pop()
    for button in buttons:
        new_value = press(button, value)
        if new_value > 9999 or new_value in seen:
            continue
        seen.add(new_value)
        stack.append(new_value)

result = sum(seen)
print(f"Part 2: {result}")
