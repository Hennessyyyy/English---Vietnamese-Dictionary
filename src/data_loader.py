def load_dictionary(filepath: str) -> list[tuple[str, str, str, str]]:
    entries = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.rstrip("\r\n").split("\t")
            if len(parts) == 4:
                entries.append((parts[0], parts[1], parts[2], parts[3]))
    return entries