def read_file() -> str:
    """
    Reads the file as a string

    Returns:
        The string of actions
    """
    with open("2026/2.txt", "r") as f:
        ids = []
        for i in f:
            return i

def follow_actions(actions: str) -> int:
    """
    Processes the actions to travel through the waypoints

    Args:
        actions: The string containing the actions

    Returns:
        The total distance travelled
    """
    order = ["r", "o", "y", "g", "b", "v", "r", "o", "y", "g", "b", "v"]
    distance = 0
    index = 0
    for a in actions:
        step = order.index(a, index + 1) - index
        distance += step
        index = distance % 6
    return distance

def reorder(actions: str) -> int:
    """
    Reorders and processes the actions to travel the most possible distance

    Args:
        actions: The string containing the actions

    Returns:
        The total distance travelled
    """
    remove = ["r", "v", "b", "g", "y", "o"]
    order = ["r", "o", "y", "g", "b", "v", "r", "o", "y", "g", "b", "v"]
    distance = 0
    index = 0
    for a in remove:
        while a in actions:
            step = order.index(a, index + 1) - index
            distance += step
            index = distance % 6
            location = actions.index(a)
            actions = actions[:location] + actions[location + 1: ]
    return distance
            


if __name__ == "__main__":
    actions = read_file()
    print("Part 1", follow_actions(actions))
    print("Part 2", reorder(actions))