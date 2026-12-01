# Entry program for a make.fun one-line contest.
# Wall card, 3026: the microwave outlived the meal it warmed.
LINE = "A microwave oven, 2026, in which humans placed cold food, pressed a single button, and stood watching it revolve, as if supervision improved the outcome, then ignored its beep until the food was cold again."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
