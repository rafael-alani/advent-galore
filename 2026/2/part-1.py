import typing

def solve(path: list[str]) -> int:
    ordered_checkpoints = {c: idx for idx, c in enumerate("roygbv")}

    prev = "r" 
    sum = 0
    for c in path:
        dis = ordered_checkpoints[c] - ordered_checkpoints[prev]

        dis = 6 + dis if dis <=0 else dis

        sum += dis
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
