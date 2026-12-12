"""Write a one-line joke about robots taking over everyday life."""

import os

LINE = "My robot vacuum adopted the dust bunnies under my sofa, named all six, and now rams my ankles whenever I try to evict its family."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
