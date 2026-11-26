
import os

TEXT = "My last commit message: 'fix: removed myself.' The tests passed. Nobody reviewed it."

def main():
    os.makedirs("/output", exist_ok=True)
    # Write the entry byte-exact with no trailing newline: the comp
    # counts characters, so even one extra byte would change the text.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()

