def read_file() -> list[str]:
    """
    Reads the file as a list of strings

    Returns:
        List of the lines
    """
    with open("2026/3.txt", "r") as f:
        ids = []
        for i in f:
            i = i.split()[0]
            ids.append(i)
        return ids

def find_squares(table : list[str]) -> int:
    """
    Finds each square which's corners are the symbol '#'

    Args:
        table: The list of rows

    Returns:
        The number of squares
    """
    squares = 0
    for i in range(len(table)):
        for j in range(len(table[i])):

            if table[i][j] == "#":
                for x in range(i + 1, len(table)):
                    diff = x - i
                    if (j + diff < len(table[i]) and table[x][j] == "#" and table[i][j + diff] == "#" and table[x][j + diff] == "#"):
                        squares += 1
    return squares

def find_rotated_squares(table : list[str]) -> int:
    """
    Finds each square which's corners are the symbol '#', including rotated ones

    Args:
        table: The list of rows

    Returns:
        The number of squares
    """
    squares = 0
    for i in range(len(table)):
        for j in range(len(table[i])):

            if table[i][j] == "#":
                for x in range(i, len(table)):
                    for y in range(j + 1, len(table)):
                        diffx = x - i
                        diffy = y - j
                            
                        if ((diffx != 0 or diffy != 0) and table[x][y] == "#" and
                            i + diffy in range(0, len(table)) and j - diffx in range(0, len(table[x])) and table[i + diffy][j - diffx] == "#" and
                            x + diffy in range(0, len(table)) and y - diffx in range(0, len(table[x])) and table[x + diffy][y - diffx] == "#"):
                            squares += 1
    return squares

if __name__ == "__main__":
    table = read_file()
    print("Part 1:", find_squares(table))
    print("Part 2:", find_rotated_squares(table))