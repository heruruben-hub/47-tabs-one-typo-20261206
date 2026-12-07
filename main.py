import os

# Teh Industries: one reason, written to /output/entry.txt.
ENTRY = "The typo was 'teh' in the homepage headline, so I opened 47 tabs, joined a 2009 forum defending it as a dialect, and incorporated Teh Industries before lunch."
LIMIT = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
