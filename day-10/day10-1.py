import re
from itertools import product

def parse_lines(line):
    match = re.search(r'\[([.#]+)\]', line)
    target = [1 if char == '#' else 0 for char in match.group(1)]

    buttons = []
    for m in re.finditer(r'\(([0-9,]+)\)', line):
        indices = [int(x) for x in m.group(1).split(',')]
        buttons.append(indices)

    return target, buttons

def min_presses(target, buttons, num_lights):
    n = len(buttons)
    min_count = float('inf')

    for combo in product([0, 1], repeat=n):
        state = [0] * num_lights

        for i, pressed in enumerate(combo):
            if pressed:
                for index in buttons[i]:
                    state[index] ^= 1

        if state == target:
            count = sum(combo)
            min_count = min(min_count, count)
    
    return min_count


def solve(filename):
    total = 0

    with open(filename, 'r') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue

            target, buttons = parse_lines(line)
            num_lights = len(target)
            result = min_presses(target, buttons, num_lights)
            total += result

        return total
    

if __name__ == "__main__":
    filename = 'day-10/input.txt'
    result = solve(filename)
    print(f"Total minimum presses: {result}")