# Entry program for a make.fun one-line contest.
# A 3026 museum wall card: flat curatorial voice, one sentence, no winking.
LINE = "Wi-Fi router, 2026: a small blinking box that carried the household's entire social life, and which its owners unplugged and plugged back in, ritualistically, whenever anything went wrong."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
