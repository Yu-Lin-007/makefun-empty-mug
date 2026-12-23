from pathlib import Path

ENTRY = "It's 3 p.m., I'm empty, and you're staring into me like coffee refills itself out of pity."


def main():
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
