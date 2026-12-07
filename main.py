import os

LINE = "Name: Gold Bar Cat. Hook: A cream kitten guards treasure by sleeping on it and knocking everything else off. Core loop: Place valuables, distract the cat, rescue falling objects in 30 seconds. Why replay: Every room, cat mood, and physics bounce changes the rescue."


def get_line():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(get_line() + "\n")
    except OSError:
        pass
    print(get_line())


if __name__ == "__main__":
    main()
