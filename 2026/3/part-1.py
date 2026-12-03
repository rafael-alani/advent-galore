from collections import defaultdict
from itertools import product
import typing


def solve(matrix: list[list[bool]]) -> int:
    r, c = len(matrix), len(matrix[0])
    
    count = 0
    rowTreeMap: dict[int, list[tuple[int, int]]] = defaultdict(list)
    colTreeMap: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for i in range(r):
        for j in range(c):
            if matrix[i][j]:
                rowTreeMap[i].append((i,j))
                colTreeMap[j].append((i,j))

    

    for i in range(r):
        for j in range(c):
            if matrix[i][j]:
                rowNeigh = rowTreeMap[i] 
                colNeigh = colTreeMap[j]

                for (rn, cn) in product(rowNeigh, colNeigh):
                    row, col = cn[0], rn[1]
                    if row > i and col > j and row - i == col - j and matrix[row][col]:
                            count += 1
    
    return count
    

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
    
