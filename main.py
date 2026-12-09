ENTRY = "Crack a jammy six-minute egg over the steaming noodles so its golden yolk melts into the broth, turning a cheap packet into a silky, restaurant-grade bowl."

assert 1 <= len(ENTRY) <= 180, f"ENTRY must be 1-180 chars, got {len(ENTRY)}"
assert ENTRY.strip(), "ENTRY must not be only whitespace"
assert "\n" not in ENTRY, "ENTRY must be a single line"


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
