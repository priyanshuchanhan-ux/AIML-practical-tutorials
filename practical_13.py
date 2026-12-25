def valid_state(blocks, on, on_table, clear):
    blocks, on_table, clear = set(blocks), set(on_table), set(clear)
    if not on_table <= blocks or not clear <= blocks:
        return False
    if not set(on) <= blocks or not set(on.values()) <= blocks:
        return False
    if len(set(on.values())) != len(on):
        return False  # At most one block directly on each block
    if set(on) & on_table or set(on) | on_table != blocks:
        return False
    if clear != blocks - set(on.values()):
        return False
    for block in blocks:
        seen = set()
        while block in on:
            if block in seen:
                return False
            seen.add(block)
            block = on[block]
    return True

if __name__ == "__main__":
    print(valid_state({"A", "B", "C"}, {"A": "B"}, {"B", "C"}, {"A", "C"}))
