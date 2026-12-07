import os

# One spoken GPS line to a lost driver: a confident reroute that
# cheerfully reframes being lost as the scenic route itself.
LINE = "In 400 feet, turn left onto Old Mill Road, then keep going until the pavement ends. Congratulations, you have found the scenic route to being lost."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
