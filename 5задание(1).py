import random
import string
from pathlib import Path

# ---------------- Задание 1 ----------------
def create_random_filenames(directory: str, count: int = 10, length: int = 8) -> None:
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)

    for _ in range(count):
        filename = ''.join(random.choices(string.ascii_letters + string.digits, k=length)) + ".txt"
        file_path = path / filename
        file_path.touch()

    for file in path.iterdir():
        print(file.resolve())


if __name__ == "__main__":
    create_random_filenames("random_files")
