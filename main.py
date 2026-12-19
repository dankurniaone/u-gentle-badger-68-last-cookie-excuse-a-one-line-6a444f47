import os

LINE = (
    "I ate the last cookie because your name was on it in blue frosting, "
    "and I had to stop anyone using it to forge your signature."
)


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(".", "output", "entry.txt"))

    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except Exception:
            pass


if __name__ == "__main__":
    write_entry()
    print(LINE)
