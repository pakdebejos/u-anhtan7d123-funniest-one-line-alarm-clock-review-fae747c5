"""Nine-Minute Loan: one-line entry for make.fun.

The program writes exactly one line - a one-line review of my own alarm clock and its merciless snooze button - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 115 UTF-8 characters, inside the 1-140 gate.
"""
import os

LINE = 'Five stars: it screams at 6:30 like I owe it money, and the snooze button is just a nine-minute loan with interest.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
