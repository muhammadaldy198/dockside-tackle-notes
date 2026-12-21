"""Write one dad text reply to /output/entry.txt."""

import os

LINE = (
    "Marcus, Uncle Ray just caught a 14-inch bass on your rod. "
    "He says it's his now. Bring sandwiches. "
    "You're the net man. -Dad"
)


def write_line():
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(write_line() + "\n")


if __name__ == "__main__":
    main()
