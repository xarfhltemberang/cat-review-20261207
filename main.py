"""Cat Review entry program: writes the one-line cat review to /output/entry.txt."""
import os

ENTRY = "Two stars: food's late, doors stay shut, my bed is his warm laptop, and the 3am zoomies are somehow my fault."

def main():
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"entry written: {len(ENTRY)} chars, 1 line")

if __name__ == "__main__":
    main()
