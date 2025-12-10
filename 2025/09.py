def read_file() -> list[tuple[int, int]]:
    """
    Reads the file of coordinates, and stores them as tuples of integers.

    Returns:
        Returns the coordinates.
    """
    t = []
    with open("2025/9.txt", "r") as f:
        for i in f:
            l = i.split(",")
            t.append((int(l[0]), int(l[1])))
    return t

def biggest_square(t: list[tuple[int, int]]) -> int:
    """
    Calculates the area of the biggest rectangle that can be constructed 
    where 2 of its opposite vertices are the polygon's vertices.

    Args:
        t: The coordinates of the polygon's vertices.

    Returns:
        The area of the rectangle.
    """
    biggest = 0
    for i in range(len(t)):
        for j in range(i + 1, len(t)):
            x1, y1 = t[i]
            x2, y2 = t[j]
            biggest = max(biggest, (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1))
    return biggest

def check_intersect(t: list[tuple[int, int]]) -> int:
    """
    Calculates the area of the biggest rectangle that can be constructed 
    where 2 of its opposite vertices are the polygon's vertices, and the rectangle is completely inside the polygon.

    Args:
        t: The coordinates of the polygon's vertices.

    Returns:
        The area of the rectangle.
    """
    biggest = 0
    for i in range(len(t)):
        for j in range(i + 1, len(t)):
            x1, y1 = t[i]
            x2, y2 = t[j]
            xleft, xright = min(x1, x2), max(x1, x2)
            ydown, yup = min(y1, y2), max(y1, y2)
            bad = False
            for l in range(len(t)):
                x3, y3 = t[l]
                x4, y4 = t[(l + 1) % len(t)]
                xlleft, xlright = min(x3, x4), max(x3, x4)
                yldown, ylup = min(y3, y4), max(y3, y4)
                if not (xlright <= xleft or ylup <= ydown or
                        xlleft >= xright or yldown >= yup):
                    bad = True
                    break
            if not bad:
                biggest = max(biggest, (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1))
    return biggest

if __name__ == "__main__":
    t = read_file()
    print("Part 1:", biggest_square(t))
    print("Part 2:", check_intersect(t))