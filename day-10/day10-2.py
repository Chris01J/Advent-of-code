import re
from scipy.optimize import linprog, milp, Bounds, LinearConstraint
import numpy as np


def parse_lines(line):

    buttons = []
    for m in re.finditer(r'\(([0-9,]+)\)', line):
        indices = [int(x) for x in m.group(1).split(',')]
        buttons.append(indices)

    match = re.search(r'{([0-9,]+)\}', line)
    targets = [int(x) for x in match.group(1).split(',')]

    return targets, buttons

def min_presses(buttons, targets):
    num_buttons = len(buttons)
    num_counters = len(targets)

    A = np.zeros((num_counters, num_buttons))
    for i, button in enumerate(buttons):
        for j in button:
            if j < num_counters:
                A[j, i] = 1

    c = np.ones(num_buttons)
    b = np.array(targets)

    constraints = LinearConstraint(A, b, b)
    integrality = np.ones(num_buttons)
    bounds = Bounds(lb=0, ub=np.inf)

    result = milp(c=c, constraints=constraints, bounds=bounds, integrality=integrality)

    if result.success:
        return int(round(result.fun))
    else:
        return None
    
def solve(filename):
    total = 0

    with open(filename, 'r') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue

            targets, buttons = parse_lines(line)
            result = min_presses(buttons, targets)

            if result is not None:
                total += result
            else:
                print(f"Line {line_num}: No solution found.")
    
    return total

if __name__ == "__main__":
    filename = 'day-10/input.txt'
    result = solve(filename)
    print(f"Total minimum presses: {result}")