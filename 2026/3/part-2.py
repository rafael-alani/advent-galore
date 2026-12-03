from collections import defaultdict
from itertools import product
import typing


from itertools import product


def solve(matrix: list[list[bool]]) -> int:
    trees = {
        (i, j)
        for i in range(len(matrix))
        for j in range(len(matrix[0]))
        if matrix[i][j]
    }

    count = 0

    for (r1, c1), (r2, c2) in product(trees, repeat=2):
        if (r1, c1) == (r2, c2):
            continue

        dr = r2 - r1
        dc = c2 - c1

        C = (r2 + dc, c2 - dr)
        D = (r1 + dc, c1 - dr)

        if C in trees and D in trees:
            count += 1

    return count // 4

if __name__ == "__main__":
    matrix = []
    
    while True:
        line = input().strip()

        if line == "":
            break
        
        row = [True if c == "#" else False for c in line]

        matrix.append(row)


    res = solve(matrix)

    print(res)
    
