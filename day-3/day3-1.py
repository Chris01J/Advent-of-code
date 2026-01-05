

def max_joltage(bank):
    
    max_val = 0

    for i in range(len(bank)):
        for j in range(i + 1, len(bank)):
            val = int(bank[i] + bank[j])
            max_val = max(max_val, val)
    return max_val

def solution(filename):
    with open(filename) as f:
        banks = f.read().strip().split("\n")

    total = 0
    for bank in banks:
        joltage = max_joltage(bank)
        total += joltage
    return (total)

result = solution("day-3/input.txt")
print(result)