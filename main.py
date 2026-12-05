"""Write the one-line petty grievance to the grader's output file."""

import os

LINE = "Your Wi-Fi password was right the first time. I just wanted to watch you type it four times."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)  # the grader mounts /output, but never assume it exists
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
