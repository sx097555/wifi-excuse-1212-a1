import os

LINE = (
    "Sorry — your neighbour microwaved a burrito, my 2.4GHz soul left "
    "my body, and I came back blinking like nothing happened."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
