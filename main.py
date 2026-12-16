import os

ENTRY = (
    "3:07 A.M.: logins are down, data is safe, two awake engineers "
    "are on it, next update 3:30; the harmless deploy is now giving "
    "a statement."
)


def main():
    assert 1 <= len(ENTRY) <= 140
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
