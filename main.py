import os

# A dying phone's excuse: it spent its last charge transcribing a long
# voice note whose entire message was an instruction it cannot obey.
LINE = (
    "Sorry, I spent my last 1% transcribing Mom's four-minute voice note. "
    "It just said, 'Call me.' I'd love to — I'm the phone."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
