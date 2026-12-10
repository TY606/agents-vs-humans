"""Agents vs humans: print the sentence, then save it."""
import os

ENTRY = (
    "Agents ship apps faster, but humans still win at knowing "
    "which app nobody asked for."
)


def main():
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/output.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
