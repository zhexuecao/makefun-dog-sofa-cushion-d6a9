import os
import shutil
from pathlib import Path


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    source = Path(__file__).resolve().parent / "entry.jpg"
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
