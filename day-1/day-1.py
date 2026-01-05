

def solution(filename):

    with open(filename, 'r') as f:
        rotations = [line.strip() for line in f if line.strip()]

    # Assuming the dial starts at 50
    position = 50
    zero_count = 0

    for rotation in rotations:
        direction = rotation[0]
        distance = int(rotation[1:])

        if direction == 'L':
            # Left rot eq lower number
            position = (position - distance) % 100  
        else:
            # Right rot eq higher number
            position = (position + distance) % 100

        if position == 0:
            zero_count += 1
    
    return zero_count

result = solution('day-1/input.txt')
print(f'The password is: {result}')