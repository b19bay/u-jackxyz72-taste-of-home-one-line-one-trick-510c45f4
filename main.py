import os

LINE = (
    "Grandma's meatballs: 500g beef, one grated onion, bread soaked in "
    "100ml milk, simmered 40 minutes in tomato sauce till glossy and "
    "steaming; she rolls 24, counts 24, asks who took one."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
