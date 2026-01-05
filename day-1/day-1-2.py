import math

def solve(filename):

    with open(filename) as f:
        rotations = [line.strip() for line in f if line.strip()]

    position = 50
    zero_counter = 0

    
    for rotation in rotations:
        direction = rotation[0]
        distance = int(rotation[1:])

        if direction == 'L':
            start = position
            end = position - distance
            times_through_zero = math.ceil(start / 100) - math.ceil(end / 100)
            # times_through_zero = (start // 100) - (end // 100)
            zero_counter += times_through_zero
            position = (position - distance) % 100
        
        else:
            start = position
            end = position + distance
            times_through_zero = (end // 100) - (start // 100)
            zero_counter += times_through_zero
            position = (position + distance) % 100

    return zero_counter

result = solve('day-1/input.txt')
print(f'The password is: {result}')