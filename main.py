import os
import shutil


def main():
    # Wordless frame: the guard dog proudly holds the cookie-jar lid
    # while the raccoon it boosted onto the counter raids the snacks.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
    if not 0 < os.path.getsize(src) <= 1_048_576:
        raise SystemExit("entry image must be a whole picture of at most 1 MiB")
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
