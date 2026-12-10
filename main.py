import os

LINE = "Your session expired, taking the unsaved form, the perfect reply, and the last of my patience with it."


def main():
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
