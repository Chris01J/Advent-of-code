

with open ("day-6/input.txt") as f:
    lines = [line.rstrip('\n') for line in f.readlines()]



max_len = max(len(line) for line in lines)

lines = [line.ljust(max_len) for line in lines]

operator_line = lines[-1]
number_lines = lines[:-1]

grand_total = 0
col = max_len - 1

while col >= 0:
    while col >= 0 and all(line[col] == ' ' for line in lines):
        col -= 1
    
    if col < 0:
        break

    end_col = col

    while col >= 0 and not all(line[col] == ' ' for line in lines):
        col -= 1
    start_col = col + 1

    numbers = []
    for c in range(start_col, end_col + 1):
        digits = ""

        for line in number_lines:
            char = line[c]

            if char.isdigit():
                digits += char

        if digits:
            numbers.append(int(digits))

    operator = None
    for c in range(start_col, end_col + 1):
        if operator_line[c] in '+*':
            operator = operator_line[c]
            break

    if operator == '+':
            result = sum(numbers)
    elif operator == '*':
        result = 1
        for number in numbers:
            result *= number
        
    grand_total += result

print(grand_total)