import os

ENTRY = (
    "BTC $46,180 Friday, Dec 18: a hot November PPI Tuesday revives "
    "2027 Fed-hike pricing, lifting yields and the dollar until "
    "the fragile ETF bid fades."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
