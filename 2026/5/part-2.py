import typing
from functools import reduce

def solve(buttons: list[str]) -> int:
    numbers = set()
    def applyOperation(acc: int, operation: str) -> int:
        currAcc = acc

        if "->" in operation:
            a, b = operation.split("->")
            acc = int("".join([b 
                if digit == a else digit for digit in list(str(acc))]))
        elif "*" in operation:
            a = int(operation[1])
            acc = acc * a
        elif '/' in operation:
            a = int(operation[1])
            acc = acc // a
        elif len(operation) == 1:
            a = int(operation[0])
            acc = acc * 10 + a
        elif "oct" == operation:
            acc = int(oct(acc)[2:])
        elif "bksp" == operation:
            acc = acc // 10 
        
        if acc >= 10000:
            return currAcc
        else:
            return acc

        raise ValueError("Parsing wrong")

    stack = [0]
    while stack:
        curr = stack.pop()
    
        if curr in numbers or curr >= 10000:
            continue

        numbers.add(curr)
        
        for button in buttons:
            next = applyOperation(curr, button)
            
            if next not in numbers:
                stack.append(next)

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
