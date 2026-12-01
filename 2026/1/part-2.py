import typing
from collections import Counter
from math import prod

def solve(numbers: list[int]) -> int:
    counts = Counter(numbers)

    pairs = sorted(list(counts.items()), key = lambda x: x[1], reverse = True)

    nums = [num[0] for num in pairs]

    return prod(nums[-3:])

if __name__ == '__main__':

    numbers = []
    while True:
        curr = input().strip()
        if curr == '':
            break
            
        numbers.append(int(curr))

    result = solve(numbers)

    print(result)
        
