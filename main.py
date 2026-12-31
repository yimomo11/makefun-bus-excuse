import os

LINE = (
    "Sorry, I saw you — but the man in the back had just balanced a "
    "brimming bowl of noodles on his knees, and one proper stop would "
    "have made me the villain of his lunch while the depot clock was "
    "already glaring at me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
