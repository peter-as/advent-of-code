def read_file() -> list[str]:
    """
    Reads the file as a list of strings

    Returns:
        List of the lines
    """
    with open("2026/4.txt", "r") as f:
        ids = []
        for i in f:
            i = i.split()[0]
            ids.append(i)
        return ids

def find_shortest_instruction(codes: list[str]) -> int:
    """
    Calculates how long the shortest instruction for each barcode is.

    Args:
        codes: The list of barcodes

    Returns:
        The sum of the length of the instructions
    """
    total = 0
    for barcode in codes: # Go through each barcode
        for length in range(1, len(barcode) + 1): # Consider lengths of instructions
            success = True
            for cycle in range(length): # Check for each character in the instruction
                character = "?"
                pos = cycle
                while pos < len(barcode):
                    if barcode[pos] == "?" or barcode[pos] == character:
                        pos += length
                    elif character == "?":
                        character = barcode[pos]
                        pos += length
                    elif character != barcode[pos]:
                        success = False
                        break
                if not success:
                    break
            if success:
                total += length
                break
    return total


if __name__ == "__main__":
    codes = read_file()
    print("Part 1:", find_shortest_instruction(codes))
    print("Part 2:", find_shortest_instruction([''.join(codes)]))
