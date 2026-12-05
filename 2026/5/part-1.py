import typing
from functools import reduce

def solve(buttons: list[str]) -> int:
    numbers = set()
    def applyOperation(acc: int, operation: str) -> int:
        if "->" in operation:
            a, b = operation.split("->")
            return int("".join([b 
                if digit == a else digit for digit in list(str(acc))]))
        elif "*" in operation:
            a = int(operation[1])
            return acc * a
        elif '/' in operation:
            a = int(operation[1])
            return acc // a
        elif len(operation) == 1:
            a = int(operation[0])
            return acc * 10 + a
        elif "oct" == operation:
            return int(oct(acc)[2:])
        elif "bksp" == operation:
            return acc // 10 
        
        raise ValueError("Parsing wrong")
    
    # lmao, why am i storing the whole list of opeartions? for fun ig
    def backtrack(idx = 0, operations: list[str] = []):
        if len(operations)  == 3:
            numbers.add(reduce(applyOperation, operations, 0))
            return

        for button in buttons:
            backtrack(idx, [*operations, button]) 

    backtrack()

    return sum(numbers)

if __name__ == "__main__":
    buttons = []

    while True:
        line = input()
        if line == "":
            break

        buttons = [button[1:-1] for button in line.split(" ")]
    
    res = solve(buttons)

    print(res)
