

with open ("day-6/input.txt") as f:
    lines = [line.rstrip('\n') for line in f.readlines()]



max_len = max(len(line) for line in lines)

lines = [line.ljust(max_len) for line in lines]

operator_line = lines[-1]
number_lines = lines[:-1]

grand_total = 0
col = 0

while col < max_len:
    while col < max_len and all(line[col] == ' ' for line in lines):
        col += 1
    if col >= max_len:
        break

    start_col = col
    while col < max_len and not all(line[col] == ' ' for line in lines):
        col += 1
    end_col = col

    numbers = []
    for line in number_lines:
        chunk = line[start_col:end_col].strip()
        if chunk:
            numbers.append(int(chunk))

    operator = operator_line[start_col:end_col].strip()

    if operator == '+':
        result = sum(numbers)
    elif operator == '*':
        result = 1
        for number in numbers:
            result *= number
    
    grand_total += result

print(grand_total)