"""One Line to Your Boss You'd Never Send -- make.fun entry.

Writes a single original line to /output/entry.txt and prints it.
"""

import os

LINE = "You ping 'u up?' at 2:14am about the deck, so I reply 'yes, updating my resume' with the recruiter cc'd."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
