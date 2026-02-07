def second_index(text: str, some_str: str) -> int | None:
    first = text.find(some_str)
    if first == -1:
        return None
    second = text.find(some_str, first + len(some_str))
    if second == -1:
        return None
    return second


print("OK")


