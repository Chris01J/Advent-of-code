
def is_repeated_pattern(n):
    s = str(n)
    length = len(s)

    for pattern_len in range(1, length // 2 + 1):
        if length % pattern_len == 0:
            pattern = s[:pattern_len]
            repetitions = length // pattern_len
            if pattern * repetitions == s:
                return True
            
    return False


def solution(input_text):
    ranges = []
    for part in input_text.strip().split(','):
        if '-' in part:
            start, end = part.split('-')
            ranges.append((int(start), int(end)))

    invalid_ids = set()

    for start, end in ranges:
        for num in range(start, end + 1):
            if is_repeated_pattern(num):
                invalid_ids.add(num)
    return sum(invalid_ids)

with open ('day-2/input.txt', 'r') as f:
    input_text = f.read()

result = solution(input_text)
print(result)
    