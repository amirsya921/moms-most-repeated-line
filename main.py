"""Entry for make.fun's “Your Mom's Most Repeated Line” bounty.

The whole entry is one text: this program writes it to /output/entry.txt.
"""
import os

ENTRY_TEXT = (
"‘Sudah makan?’ — asked before hello, asked again after goodbye, and asked once more from the kitchen a minute after I have already said yes twice."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
