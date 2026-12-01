def read_file() -> list[int]:
    """
    Reads the file as a string

    Returns:
        A list consisting of the ids
    """
    with open("2026/1.txt", "r") as f:
        ids = []
        for i in f:
            ids.append(int(i))
        return ids

def find_most_common(ids: list[int], reverse: bool) -> int:
    """
    Finds the frequency of each IDs, and multiplies the last 3 IDs

    Args:
        ids: The list of IDs
        reverse: If the first 3 IDs should be considered instead of the last ones

    Returns:
        The product of the last 3 IDs
    """
    frequency = {}
    for i in ids:
        if (i not in frequency):
            frequency[i] = 0
        frequency[i] += 1
    sorted_frequency = list(dict(sorted(frequency.items(), key = lambda item: item[1])))
    if reverse:
        sorted_frequency = sorted_frequency[::-1]
    return sorted_frequency[-1] * sorted_frequency[-2] * sorted_frequency[-3]


if __name__ == "__main__":
    ids = read_file()
    print("Part 1:", find_most_common(ids, False))
    print("Part 2:", find_most_common(ids, True))