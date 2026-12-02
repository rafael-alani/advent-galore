import typing
from collections import Counter

def solve(path: list[str]) -> int:
    ordered_checkpoints = {c: idx for idx, c in enumerate("roygbv")}

    #part 2
    hypothetical_furthest = "rvbgyo"
    counts = Counter(path)
    
    prev = "r" 
    sum = 0
    for c in hypothetical_furthest:
        if c in counts:
            dis = ordered_checkpoints[c] - ordered_checkpoints[prev]

            dis = 6 + dis if dis <=0 else dis

            sum += dis 

            #part 2
            sum += 6 * (counts[c] - 1) 
            prev = c

    return sum
            
if __name__ == "__main__":
    path = []
    
    while True:
        line = input()
        if line == "":
            break

        path = list(line)
        
    solution = solve(path) 

    print (solution)
