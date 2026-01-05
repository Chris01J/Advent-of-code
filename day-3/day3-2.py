

def max_joltage_12(bank):

    digits = list(bank)
    to_remove = len(digits) - 12

    for _ in range(to_remove):
        removed = False

        for i in range(len(digits) - 1):
            if digits[i] < digits[i + 1]:
                digits.pop(i)
                removed = True
                break
            
        if not removed:
            digits.pop()
    return int(''.join(digits))


def solution(filename):
    with open(filename) as f:
        banks = f.read().strip().split("\n")

    total = 0
    for bank in banks:
        bank.strip()
        
        if bank:
            joltage = max_joltage_12(bank)
            total += joltage

    return (total)

result = solution("day-3/input.txt")
print(result)