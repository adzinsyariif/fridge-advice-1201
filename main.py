"""Write one line of terrible appliance advice to /output/entry.txt."""

import os

LINE = "Leave the front door unlocked tonight, the burglars already know you are home alone anyway."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
