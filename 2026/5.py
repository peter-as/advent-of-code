import math

def read_file() -> list[str]:
    """
    Reads the file as a list of strings

    Returns:
        List of the lines
    """
    with open("2026/5.txt", "r") as f:
        for i in f:
            i = i.split()
            return i

def _add(n: int, w: int) -> int:
    """Adds a new digit to the number"""
    if n == 0:
        return w
    return int(str(n) + str(w))

def _multiply(n: int, w: int) -> int:
    """Multiplies the number"""
    return n * w

def _divide(n: int, w: int) -> int:
    """Divides the number"""
    return int(math.floor(n / w))

def _replace(n: int, a: int, b: int) -> int:
    """Replaces each occurence of a with b in the number"""
    return int(str(n).replace(str(a), str(b)))

def _bksp(n: int) -> int:
    """Removes the last digit of the number"""
    if len(str(n)) == 1:
        return 0
    return int(str(n)[: -1])

def _octal(n: int) -> int:
    """Turns the number into octal representation"""
    return int(oct(n)[2:])

def _match_button(button: str, n: int) -> int:
    """Match the button to the right operation and perform it"""
    if button == "[bksp]":
        return _bksp(n)
    elif button == "[oct]":
        return _octal(n)
    elif button[0:2] == "[/":
        return _divide(n, int(button[2: -1]))
    elif button[0:2] == "[*":
        return _multiply(n, int(button[2: -1]))
    elif "->" in button:
        a, b = button[1: -1].split("->")
        return _replace(n, a, b)
    else:
        return _add(n, int(button[1:-1]))


def three_steps(buttons: list[str]) -> int:
    """
    Finds all the numbers possible using the buttons within 3 steps

    Args:
        buttons: The list of buttons

    Returns:
        The sum of possible numbers
    """
    numbers = {0}
    for _ in range(3):
        newNumbers = set()
        for button in buttons:
            for n in numbers:
                made = _match_button(button, n)
                newNumbers.add(made)
        numbers = numbers.union(newNumbers)
    return sum(numbers)

def all_options(buttons: list[str]) -> int:
    """
    Finds all the possible numbers that are at most 4 digits long

    Args:
        buttons: The list of buttons

    Returns:
        The sum of possible numbers
    """
    numbers = set()
    numbersAfter = {0}
    while numbers != numbersAfter:
        numbers = numbersAfter.copy()
        newNumbers = set()
        for button in buttons:
            for n in numbers:
                made = _match_button(button, n)
                if len(str(made)) <= 4:
                    newNumbers.add(made)
        numbersAfter = numbers.union(newNumbers)
    return sum(numbers)

if __name__ == "__main__":
    buttons = read_file()
    print("Part 1:", three_steps(buttons))
    print("Part 2:", all_options(buttons))