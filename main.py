import os

ENTRY = (
    "I didn't die of thirst; I died watching your neighbour lovingly mist "
    "your plastic fern every morning for two weeks while I sat beside it, "
    "real, unwatered, and too well-bred to scream."
)
LIMIT = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
