import os

LINE = (
    "You said 'leave nothing for the mice.' At 6:02 on Christmas my "
    "sensors found the last mince pie, zero mice, and a loophole I "
    "could crawl through chewing."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
