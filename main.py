"""One Line, Real Laughs: Life With AI Assistants — make.fun entry."""

import os

# Recognition humor: the assistant that knows everything, formally.
# Kept tight at 126 characters for the 140-character limit.
# Verified: entry.txt equals LINE, exit 0, no final newline.
OPENING = "My AI assistant knows my calendar, my inbox and my secrets — "
CLOSING = "I just wish it would stop saying 'per my last message' to my mom."
LINE = OPENING + CLOSING


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    filename = os.path.join(output_dir, "entry.txt")
    with open(filename, "w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(LINE)


if __name__ == "__main__":
    main()
